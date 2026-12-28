#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
validate.py — 週度驗證報告。讀 db 不寫 db,輸出 reports/validate_<資料迄日>.md + console 摘要。
零第三方依賴。報酬一律用還原收盤(daily_metrics.close_adj)。

驗什麼:
  ① 元素 IC:族群內(=汰弱留強的正確量尺)與混池,分 全期/OOS/修正/多頭
  ② tier 前瞻超額(vs 族群中位)與 tier「轉移」事件(升層/降層才是交易訊號)
  ③ 蓄勢濾網 cohort(含 v1/v2 對照於 ①②)
  ④ 族群層:med_dip 最高者領漲命中率、各 state 的族群前瞻超額
  ⑤ 市值公平性監測(影子因子 + tier 佔用 by 市值三分位)
  ⑥ 觀察因子(Phase 4a:TDCC 大戶/借券賣出餘額——未計分,IC 追蹤等 OOS 裁決歸宿)

判讀紀律:
  * IS_CUTOFF 前只作歷史診斷；現行規則與舊版快照不得接成同一條 OOS。
  * OOS 只認 `oos_*_snapshots` 的 as-seen 首次正式發布快照；cutoff 後但沒有快照的
    restated history 不得進 OOS。前瞻成熟仍需 2~4 週累積。
  * 前瞻視窗重疊 → 顯著性高估;30 檔小樣本 → 每次檢視最多調 1~2 個旋鈕。

用法:
  python scripts/validate.py           # 預設 10 日前瞻
  python scripts/validate.py --fwd 5
"""
import argparse, hashlib, json, os, sqlite3, statistics, sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import signal_structure as sig   # §⑦:元素邊際貢獻與結構指標(共用 score.WEIGHTS)
import stats_ci as sci           # §⑨:NW 標準誤 / 有效獨立觀測 / episode 計數
import hypotheses as hyp         # §⑪:事先登錄、規格雜湊凍結的可證偽假設
import ranking_views as rv       # §⑫:多視角／challenger append-only OOS 評估
import db_ro                     # 唯讀開啟(強制 docstring 宣稱的「不寫 db」)
import evidence_status
import validation_metrics as vm
import validation_progress as vp

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB = os.path.join(ROOT, "data", "findmind.db")
REPORTS = os.path.join(ROOT, "reports")
IS_CUTOFF = "2026-10-09"      # 同分規則修正；舊版快照只供歷史診斷，新規則另起 OOS

# ── §⑩ 淨成本下限的市場參數(不是策略旋鈕,是台股交易事實)────────────────
# 訊號在台北 18:07 之後才算出來 → close(d) 買不到。可成交的最早進場是隔日開盤。
COST_ROUND_TRIP = 0.1425 * 2 + 0.3    # 手續費 0.1425%×2 + 證交稅 0.3%(賣出)= 0.585%
COST_DISCOUNTED = 0.1425 * 0.6 * 2 + 0.3   # 手續費 6 折 = 0.471%
NET_HOLD_DAYS = (3, 5, 10, 20)        # 固定持有期敏感度，不等於依 tier 進出
NET_TIERS = ("真強", "蓄勢·外資佈局")   # 只算「可能被當進場訊號」的層
ELEMENTS = ["s_price", "s_resil", "s_vol", "s_foreign", "s_trust", "s_dip", "s_margin",
            "composite", "composite_s"]


def rankdata(x):
    idx = sorted(range(len(x)), key=lambda i: x[i])
    rk, i = [0.0] * len(x), 0
    while i < len(idx):
        j = i
        while j + 1 < len(idx) and x[idx[j+1]] == x[idx[i]]:
            j += 1
        r = (i + j) / 2 + 1
        for k in range(i, j + 1):
            rk[idx[k]] = r
        i = j + 1
    return rk


def spearman(a, b, minn=6):
    p = [(x, y) for x, y in zip(a, b) if x is not None and y is not None]
    if len(p) < minn:
        return None
    xa, yb = rankdata([q[0] for q in p]), rankdata([q[1] for q in p])
    mx, my = statistics.mean(xa), statistics.mean(yb)
    num = sum((x - mx) * (y - my) for x, y in zip(xa, yb))
    dx = sum((x - mx) ** 2 for x in xa) ** 0.5
    dy = sum((y - my) ** 2 for y in yb) ** 0.5
    return num / (dx * dy) if dx and dy else None


def mean(v):
    return statistics.mean(v) if v else None


def fmt_ic(v, n=None):
    if v is None:
        return "–"
    s = f"{v:+.3f}"
    return f"{s} (n={n})" if n is not None else s


def snapshot_coverage_issues(day, quality):
    """Respect captured raw-table expectations, including evidenced suspensions.

    A zero-trade official price row is still required; a date-bounded official
    capital-reduction suspension can instead exempt price as well as inst.
    Never infer that exemption merely from an observed missing row.
    """
    issues = []
    universe_n = quality.get("universe", 0)
    eligible_n = quality.get("eligible", universe_n)
    raw_expected = quality.get("raw_expected", {})
    for table in ("price", "inst", "margin", "holding", "sbl"):
        fallback = eligible_n if table == "inst" else universe_n
        expected = raw_expected.get(table, fallback)
        if (type(expected) is not int or not eligible_n <= expected <= universe_n
                or (table not in ("price", "inst") and expected != universe_n)):
            issues.append(f"{day} raw_expected.{table} 無效")
            expected = fallback
        if quality.get(table, 0) < expected:
            issues.append(f"{day} {table}={quality.get(table, 0)}/{expected}")
    for table in ("daily_scores", "daily_metrics"):
        if quality.get(table, 0) < eligible_n:
            issues.append(f"{day} {table}={quality.get(table, 0)}/{eligible_n}")
    if quality.get("market_date") != day:
        issues.append(f"{day} market 僅至 {quality.get('market_date')}")
    return issues


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fwd", type=int, default=10, help="前瞻交易日數")
    ap.add_argument("--db", default=DB, help="SQLite 路徑(測試/診斷用;預設 production db)")
    ap.add_argument("--reports", default=REPORTS, help="報告輸出目錄")
    args = ap.parse_args()
    F = args.fwd
    if F <= 0:
        ap.error("--fwd 必須大於 0")

    # docstring 寫「讀 db 不寫 db」——用 db_ro 讓那句話被強制,而不只是意圖
    # (2026-07-26 檢討:當天宣稱「全程唯讀」但 15 支腳本有 11 支沒真的唯讀開啟)
    con = db_ro.connect(args.db)
    uni = {r["stock_id"]: r["grp"] for r in con.execute("SELECT stock_id, grp FROM universe")}
    try:   # 族群清單配置化(groups 表);舊 db 退回 universe 去重
        GRPS = tuple(r[0] for r in con.execute("SELECT grp FROM groups ORDER BY ord"))
    except sqlite3.OperationalError:
        GRPS = ()
    if not GRPS:
        GRPS = tuple(sorted(set(uni.values())))
    dates = [r[0] for r in con.execute("SELECT DISTINCT date FROM daily_metrics ORDER BY date")]
    didx = {d: i for i, d in enumerate(dates)}
    cadj = {(r["date"], r["stock_id"]): r["close_adj"]
            for r in con.execute("SELECT date, stock_id, close_adj FROM daily_metrics")}
    regime = {r["date"]: r["regime"] for r in con.execute("SELECT date, regime FROM market_daily")}
    v2 = defaultdict(dict)
    for r in con.execute("SELECT * FROM daily_scores"):
        v2[r["date"]][r["stock_id"]] = r
    v1 = defaultdict(dict)
    try:
        for r in con.execute("SELECT * FROM daily_scores_v1"):
            v1[r["date"]][r["stock_id"]] = r
    except sqlite3.OperationalError:
        pass
    gm = defaultdict(dict)
    for r in con.execute("SELECT * FROM group_metrics"):
        gm[r["date"]][r["grp"]] = r
    met = defaultdict(dict)
    for r in con.execute("SELECT date, stock_id, dist_hi60, down_rs20, rs20, ret1, close FROM daily_metrics"):
        met[r["date"]][r["stock_id"]] = r
    obs = defaultdict(dict)   # §⑥ 觀察因子;舊 db 無欄位 → None,整節略過
    try:
        for r in con.execute("SELECT date, stock_id, tdcc_date, tdcc_big400_chg, tdcc_big1000_chg, "
                             "tdcc_people_chg, sbl_chg10, fpct_chg20 FROM daily_metrics"):
            obs[r["date"]][r["stock_id"]] = r
    except sqlite3.OperationalError:
        obs = None

    # ── OOS as-seen 快照 ──────────────────────────────────────
    # daily_scores / daily_metrics 仍保留「最新規則重算歷史」供 IS 研究；只有每日正式管線
    # append-only 留下的最早正式快照才可覆蓋進 OOS。觸發來源可為 GitHub Actions 或本地；
    # 後續同日修正版保留稽核，
    # 但不會改寫當天第一次實際發布、使用者可能已據以決策的訊號。
    snap_runs, snap_grp, snap_grps, snap_quality = {}, defaultdict(dict), {}, {}
    loaded_snap_dates = set()
    try:
        for r in evidence_status.first_official_runs(con, eligible_only=True).values():
            if r["data_date"] not in snap_runs:
                snap_runs[r["data_date"]] = r["snapshot_id"]
                snap_quality[r["data_date"]] = r["quality_json"]
        for d, run_id in snap_runs.items():
            sr = list(con.execute("SELECT * FROM oos_signal_snapshots WHERE snapshot_id=?", (run_id,)))
            if not sr:
                continue
            loaded_snap_dates.add(d)
            v2[d] = {r["stock_id"]: r for r in sr}
            met[d] = {r["stock_id"]: r for r in sr}
            if obs is not None:
                obs[d] = {r["stock_id"]: r for r in sr}
            snap_grp[d] = {r["stock_id"]: r["grp"] for r in sr}
            gs = list(con.execute("""SELECT * FROM oos_group_snapshots WHERE snapshot_id=?
                                     ORDER BY COALESCE(ord, 999), grp""", (run_id,)))
            if gs:
                gm[d] = {r["grp"]: r for r in gs}
                snap_grps[d] = tuple(r["grp"] for r in gs)
            mr = con.execute("SELECT * FROM oos_market_snapshots WHERE snapshot_id=?", (run_id,)).fetchone()
            if mr:
                regime[d] = mr["regime"]
    except sqlite3.OperationalError:
        snap_runs = {}
    legacy_snap_dates = loaded_snap_dates
    snap_dates = loaded_snap_dates & set(evidence_status.current_score_runs(con, IS_CUTOFF))

    # 多視角與 challenger 從 2026-08-13 起另有自己的 spec_sha／OOS 時鐘；不從
    # daily_scores restated history 回填。舊快照沒有此表是預期狀態。
    ranking_snapshots = defaultdict(dict)
    ranking_specs = set()
    try:
        for d, run_id in snap_runs.items():
            if d not in snap_dates or d <= IS_CUTOFF:
                continue
            for row in con.execute(
                    "SELECT * FROM oos_ranking_view_snapshots WHERE snapshot_id=?", (run_id,)):
                ranking_specs.add(row["spec_sha"])
                # 規格改版後不可把舊定義與新定義接成同一條績效序列。歷史 spec 只用來
                # 標示 drift；評估一律只吃目前 evaluator 的精確 spec_sha。
                if row["spec_sha"] == rv.SPEC_SHA:
                    ranking_snapshots[d][row["stock_id"]] = row
    except sqlite3.OperationalError:
        ranking_snapshots = defaultdict(dict)

    def grp_of(d, sid):
        return snap_grp.get(d, {}).get(sid, uni.get(sid))

    def grps_on(d):
        return snap_grps.get(d, GRPS)

    all_sids = sorted(set(uni) | {s for bys in v2.values() for s in bys})
    sh_latest = {}
    for r in con.execute("SELECT stock_id, shares_issued FROM holding "
                         "WHERE shares_issued IS NOT NULL ORDER BY date"):
        sh_latest[r["stock_id"]] = r["shares_issued"]   # 升冪覆寫 → 留最新

    def fwd(d, sid):
        i = didx.get(d)
        if i is None or i + F >= len(dates):
            return None
        a, b = cadj.get((d, sid)), cadj.get((dates[i + F], sid))
        return (b / a - 1) if (a and b) else None

    def bucket(d):
        """一天可同屬多個統計桶。"""
        bs = ["全期"]
        if d <= IS_CUTOFF:
            bs.append("IS")
        elif d in snap_dates:
            bs.append("OOS")
        else:
            bs.append("重算")   # cutoff 後但非 as-seen；只供背景，絕不可冒充 OOS
        r = regime.get(d)
        if r == 1:
            bs.append("修正")
        elif r == 0:
            bs.append("多頭")
        return bs

    # ── ① 元素 IC ──────────────────────────────────────────────
    wg = defaultdict(lambda: defaultdict(list))    # factor -> bucket -> [ic per date×group]
    pool = defaultdict(lambda: defaultdict(list))  # factor -> bucket -> [ic per date]
    # §⑨ 判讀強度用:同一份 IC 但**保留日期**。格數(date×group)不是獨立樣本——
    # 前瞻窗重疊使日 IC 自相關(實測 lag-1 ≈ +0.7),必須先收斂成「每日一個數」
    # 才能算 Newey-West 標準誤。
    wg_by_date = defaultdict(lambda: defaultdict(dict))   # factor -> bucket -> {date: [ic]}
    for d in dates:
        if d not in v2:
            continue
        bs = bucket(d)
        sids_all = [s for s in v2[d] if fwd(d, s) is not None]
        f_all = [fwd(d, s) for s in sids_all]
        cols = list(ELEMENTS)
        for el in cols:
            ic = spearman([v2[d][s][el] for s in sids_all], f_all, minn=15)
            if ic is not None:
                for b in bs:
                    pool[el][b].append(ic)
        if d in v1:
            ic = spearman([v1[d][s]["composite"] for s in sids_all if s in v1[d]],
                          [fwd(d, s) for s in sids_all if s in v1[d]], minn=15)
            if ic is not None:
                for b in bs:
                    pool["v1_composite"][b].append(ic)
        for g in grps_on(d):
            sids = [s for s in v2[d] if grp_of(d, s) == g and fwd(d, s) is not None]
            f = [fwd(d, s) for s in sids]
            for el in cols:
                ic = spearman([v2[d][s][el] for s in sids], f)
                if ic is not None:
                    for b in bs:
                        wg[el][b].append(ic)
                        wg_by_date[el][b].setdefault(d, []).append(ic)
            if d in v1:
                ic = spearman([v1[d][s]["composite"] for s in sids if s in v1[d]],
                              [fwd(d, s) for s in sids if s in v1[d]])
                if ic is not None:
                    for b in bs:
                        wg["v1_composite"][b].append(ic)

    # ── ② tier 前瞻超額 + 轉移事件 ─────────────────────────────
    def grp_med_fwd(d, g):
        v = [fwd(d, s) for s in v2.get(d, {}) if grp_of(d, s) == g]
        v = [x for x in v if x is not None]
        return statistics.median(v) if v else None

    tier_x = defaultdict(lambda: defaultdict(list))   # tier -> bucket -> [excess]
    tier_daily = defaultdict(lambda: defaultdict(list))
    for d in dates:
        if d not in v2:
            continue
        bs = bucket(d)
        gmed = {g: grp_med_fwd(d, g) for g in grps_on(d)}
        for sid, r in v2[d].items():
            f, gv = fwd(d, sid), gmed.get(grp_of(d, sid))
            if f is None or gv is None:
                continue
            for b in bs:
                tier_x[r["tier"]][b].append(f - gv)
            tier_daily[r["tier"]][d].append(100 * (f - gv))

    trans = defaultdict(lambda: defaultdict(list))   # (from,to) -> bucket -> [excess]
    for sid in all_sids:
        prev, prev_date = None, None
        for d in dates:
            r = v2[d].get(sid)
            if r is None:
                continue
            if prev is not None and r["tier"] != prev:
                f, gv = fwd(d, sid), grp_med_fwd(d, grp_of(d, sid))
                if f is not None and gv is not None:
                    for b in bucket(d):
                        # 轉移需要前後兩天的「實際發布」tier；第一份快照不能拿前一日
                        # restated tier 冒充 OOS 起點,快照中斷時也同理。
                        if b == "OOS" and (prev_date not in snap_dates or didx.get(prev_date, -2) + 1 != didx[d]):
                            continue
                        trans[(prev, r["tier"])][b].append(f - gv)
            prev, prev_date = r["tier"], d

    # ── ③ 蓄勢濾網 cohort:籌碼吃貨+價未動,按修正日抗跌分組 ──
    # 濾網存在理由:抗跌<0 組 10 日仍落後族群(v1 無濾網時蓄勢事件 −0.92%)。
    # 若 OOS 顯示該組不再落後(20 日視窗本就會收斂)→ 考慮放寬 STEALTH 的抗跌條件。
    OFF_HIGH = -0.03   # 同 score.py STEALTH_OFF_HIGH
    cohort = defaultdict(lambda: defaultdict(list))   # 分組 -> bucket -> [excess]
    cohort_daily = defaultdict(lambda: defaultdict(list))
    for d in dates:
        if d not in v2:
            continue
        bs = bucket(d)
        for sid, sc in v2[d].items():
            m = met[d].get(sid)
            if m is None or not (sc["s_foreign"] >= 2 or sc["s_dip"] >= 2):
                continue
            if not (m["dist_hi60"] is not None and m["dist_hi60"] <= OFF_HIGH):
                continue
            f, gv = fwd(d, sid), grp_med_fwd(d, grp_of(d, sid))
            if f is None or gv is None:
                continue
            key = ("抗跌≥0(放行)" if m["down_rs20"] >= 0 else "領跌<0(擋下)") \
                if m["down_rs20"] is not None else "抗跌缺值"
            for b in bs:
                cohort[key][b].append(f - gv)
            cohort_daily[key][d].append(100 * (f - gv))

    # ── ④ 族群層 ──────────────────────────────────────────────
    dip_hit = defaultdict(list)   # bucket -> [1/0]
    dip_base = defaultdict(list)  # bucket -> [隨當日族群數變動的隨機基準]
    dip_delta_daily = {}
    state_x = defaultdict(lambda: defaultdict(list))  # state -> bucket -> [group excess]
    for d in dates:
        if d not in gm:
            continue
        bs = bucket(d)
        gf = {}
        day_grps = grps_on(d)
        for g in day_grps:
            v = grp_med_fwd(d, g)
            if v is not None:
                gf[g] = v
        if day_grps and len(gf) == len(day_grps):
            uv = statistics.median(gf.values())
            dips = {g: gm[d][g]["med_dip"] for g in day_grps
                    if g in gm[d] and gm[d][g]["med_dip"] is not None}
            if len(dips) == len(day_grps):
                hit, baseline = vm.leader_hit(dips, gf)
                dip_delta_daily[d] = 100 * (hit - baseline)
                for b in bs:
                    dip_hit[b].append(hit)
                    dip_base[b].append(baseline)
            for g in day_grps:
                if g in gm[d]:
                    for b in bs:
                        state_x[gm[d][g]["state"]][b].append(gf[g] - uv)

    # ── ⑤ 市值公平性監測 ────────────────────────────────────────
    # (a) 影子因子:風險調整 rs20/σ20 vs 原始 rs20——「同一把尺」的兩種定義,
    #     若 OOS 持續分歧(尤其小型股行情期)才考慮換尺,現行評分不動。
    sigma, hist = {}, defaultdict(list)
    for d in dates:
        for sid, m in met[d].items():
            if m["ret1"] is not None:
                h = hist[sid]
                h.append(m["ret1"])
                if len(h) >= 20:
                    sigma[(d, sid)] = statistics.pstdev(h[-20:])
    ic_sz = defaultdict(lambda: defaultdict(list))
    for d in dates:
        if d not in met:
            continue
        bs = bucket(d)
        for g in grps_on(d):
            sids = [s for s in met[d] if grp_of(d, s) == g]
            f = [fwd(d, s) for s in sids]
            raw = [met[d][s]["rs20"] for s in sids]
            adj = [(met[d][s]["rs20"] / sigma[(d, s)])
                   if (met[d][s]["rs20"] is not None and sigma.get((d, s))) else None
                   for s in sids]
            for key, vals in (("rs20(原始)", raw), ("rs20/σ20(風險調整)", adj)):
                ic = spearman(vals, f)
                if ic is not None:
                    for b in bs:
                        ic_sz[key][b].append(ic)
    # (b) tier 佔用 by 族群內市值三分位(期末市值;監測同尺是否發展出持續傾斜)
    lastd = dates[-1]
    cap = {}
    for sid in uni:
        m = met.get(lastd, {}).get(sid)
        if m and m["close"] and sh_latest.get(sid):
            cap[sid] = m["close"] * sh_latest[sid]
    terc = {}
    for g in GRPS:
        sids = sorted([s for s in uni if uni[s] == g and s in cap], key=lambda s: cap[s])
        k = len(sids) // 3
        for i, s in enumerate(sids):
            terc[s] = "小" if i < k else ("大" if i >= len(sids) - k else "中")
    tsz = defaultdict(lambda: defaultdict(lambda: defaultdict(int)))
    tszN = defaultdict(lambda: defaultdict(int))
    for d in dates:
        if d not in v2:
            continue
        bs = bucket(d)
        for sid, r in v2[d].items():
            tc = terc.get(sid)
            if not tc:
                continue
            for b in bs:
                tsz[b][r["tier"]][tc] += 1
                tszN[b][tc] += 1

    # ── ⑥ 觀察因子(Phase 4a:未計分,IC 追蹤等 OOS 裁決歸宿)────
    OBS_FACTORS = ["tdcc_big400_chg", "tdcc_big1000_chg", "tdcc_people_chg", "sbl_chg10"]
    ow = defaultdict(lambda: defaultdict(list))     # factor -> bucket -> [族群內 ic](日頻)
    ow_wk = defaultdict(lambda: defaultdict(list))  # 同上,只在 TDCC 快照生效日取樣(每週一點,獨立樣本)
    ocol_in, ocol_pool = defaultdict(list), defaultdict(list)  # 與 fpct_chg20 的橫斷面相關
    if obs is not None:
        prev_td, eff = {}, {}   # eff[d]=True ⇔ 當日任一檔的生效快照日前進(=新一週 TDCC 資料上線)
        for d in dates:
            cur = {s: obs[d][s]["tdcc_date"] for s in obs.get(d, {})}
            eff[d] = any(v and v != prev_td.get(s) for s, v in cur.items())
            prev_td.update({s: v for s, v in cur.items() if v})
        for d in dates:
            if d not in obs:
                continue
            bs = bucket(d)
            for el in OBS_FACTORS:
                for g in grps_on(d):
                    sids = [s for s in obs[d] if grp_of(d, s) == g and fwd(d, s) is not None]
                    ic = spearman([obs[d][s][el] for s in sids], [fwd(d, s) for s in sids])
                    if ic is None:
                        continue
                    for b in bs:
                        ow[el][b].append(ic)
                    if el.startswith("tdcc_") and eff.get(d):
                        for b in bs:
                            ow_wk[el][b].append(ic)
            for el in ("tdcc_big400_chg", "sbl_chg10"):   # 共線性:族群內為主、混池補充
                for g in grps_on(d):
                    sids = [s for s in obs[d] if grp_of(d, s) == g]
                    ic = spearman([obs[d][s][el] for s in sids],
                                  [obs[d][s]["fpct_chg20"] for s in sids])
                    if ic is not None:
                        ocol_in[el].append(ic)
                sids = list(obs[d])
                ic = spearman([obs[d][s][el] for s in sids],
                              [obs[d][s]["fpct_chg20"] for s in sids], minn=15)
                if ic is not None:
                    ocol_pool[el].append(ic)

    # ── 輸出 ──────────────────────────────────────────────────
    last = dates[-1]
    oos_dates = sorted(d for d in snap_dates if d > IS_CUTOFF and d in didx)
    mature_oos_dates = [d for d in oos_dates if didx[d] + F < len(dates)]
    restated_post_dates = [d for d in dates if d > IS_CUTOFF and d not in snap_dates]
    n_oos, n_oos_mature = len(oos_dates), len(mature_oos_dates)
    evidence = evidence_status.maturity(snap_dates, dates, IS_CUTOFF, F)
    snapshot_quality_issues = []
    for d in oos_dates:
        try:
            q = json.loads(snap_quality[d])
            snapshot_quality_issues.extend(snapshot_coverage_issues(d, q))
        except (KeyError, TypeError, ValueError):
            snapshot_quality_issues.append(f"{d} quality_json 無法解析")
    L = []
    review_integrity_errors = []
    w = L.append
    w(f"# 驗證報告 · 資料至 {last}(前瞻 {F} 日,還原價)")
    w("")
    w(f"- 覆蓋:{dates[0]} ~ {last},共 {len(dates)} 交易日;"
      f"修正 regime {sum(1 for v in regime.values() if v == 1)} 日、"
      f"多頭 {sum(1 for v in regime.values() if v == 0)} 日、冷啟動 {sum(1 for v in regime.values() if v is None)} 日")
    w(f"- **IS/OOS 分界 {IS_CUTOFF}**(現行同分規則生效日);同 score spec 的正式 as-seen OOS 快照 "
      f"{n_oos} 日、其中前瞻 {F} 日已成熟 {n_oos_mature} 日"
      + f"；**{evidence['label']}**")
    w(f"- 樣本狀態：重疊窗有效樣本尺度 n/F={evidence['eff_obs']:.1f}(啟發式)、"
      f"連續區段 {evidence['episodes']}；{evidence['reason']}")
    w(f"- 歷史正式快照另有 {len(legacy_snap_dates - snap_dates)} 日；保留舊版訊號，"
      "不算新規則 OOS。全期／IS／市值切片只供歷史診斷，可能混合規則版本。")
    if restated_post_dates:
        w(f"- cutoff 後另有 {len(restated_post_dates)} 日僅存最新規則重算歷史"
          f"({restated_post_dates[0]}~{restated_post_dates[-1]}),**不計入 OOS**。")
    w("- 同資料日若有多次正式發布,驗證固定採最早正式快照(不分 Actions/local);後續修正版只供稽核。")
    if snapshot_quality_issues:
        w("- ⚠ OOS 快照資料品質:" + ";".join(snapshot_quality_issues))
    w("")
    w("## ① 元素 rank-IC(族群內 = 汰弱留強的正確量尺)")
    w("")
    w("> 下表只有點估計與格數。**格數不是獨立樣本**——標準誤、n/F樣本尺度與連續區段見 §⑨，未過分級門檻不依大小排名決策。")
    w("")
    w("| 因子 | 族群內·全期 | 族群內·OOS | 族群內·修正 | 族群內·多頭 | 混池·全期 |")
    w("|---|---|---|---|---|---|")
    order = ["composite_s", "composite", "v1_composite", "s_price", "s_resil", "s_trust",
             "s_foreign", "s_dip", "s_vol", "s_margin"]
    for el in order:
        if el == "v1_composite" and not v1:
            continue
        cells = [fmt_ic(mean(wg[el].get(b)), len(wg[el].get(b, []))) for b in ("全期", "OOS", "修正", "多頭")]
        w(f"| {el} | " + " | ".join(cells) + f" | {fmt_ic(mean(pool[el].get('全期')))} |")
    w("")
    w("## ② tier 前瞻超額(vs 族群中位;確認後 tier)")
    w("")
    w("| tier | n·全期 | 超額·全期 | 勝率 | n·OOS | 超額·OOS |")
    w("|---|---|---|---|---|---|")
    def pctf(v):
        return f"{v*100:+.2f}%" if v is not None else "–"
    for t in sorted(tier_x, key=lambda t: -(mean(tier_x[t].get("全期")) or -9)):
        a = tier_x[t].get("全期", [])
        o = tier_x[t].get("OOS", [])
        hit = f"{100*sum(1 for x in a if x > 0)/len(a):.0f}%" if a else "–"
        w(f"| {t} | {len(a)} | {pctf(mean(a))} | {hit} | {len(o)} | {pctf(mean(o))} |")
    w("")
    w("### tier 轉移事件(轉移日起算的前瞻超額;全期 n≥5 才列)")
    w("")
    w("| 轉移 | n·全期 | 超額·全期 | n·OOS | 超額·OOS |")
    w("|---|---|---|---|---|")
    for (a, b), buckets in sorted(
            trans.items(), key=lambda kv: -(mean(kv[1].get("全期")) or -9)):
        av, ov = buckets.get("全期", []), buckets.get("OOS", [])
        if len(av) >= 5:
            w(f"| {a} → {b} | {len(av)} | {pctf(mean(av))} | {len(ov)} | {pctf(mean(ov))} |")
    w("")
    w("## ③ 蓄勢濾網 cohort(籌碼吃貨+價未動,按修正日抗跌分組)")
    w("")
    w("| 分組 | n·全期 | 超額·全期 | 勝率 | n·OOS | 超額·OOS |")
    w("|---|---|---|---|---|---|")
    for k in ("抗跌≥0(放行)", "領跌<0(擋下)", "抗跌缺值"):
        a, o = cohort[k].get("全期", []), cohort[k].get("OOS", [])
        if not a:
            continue
        hit = f"{100*sum(1 for x in a if x > 0)/len(a):.0f}%"
        w(f"| {k} | {len(a)} | {mean(a)*100:+.2f}% | {hit} | {len(o)} | "
          + (f"{mean(o)*100:+.2f}%" if o else "–") + " |")
    w("")
    w("> 濾網存廢依 STRATEGY_VALIDATION_PROTOCOL.md：先按日配對並檢查 SE、n/F 與區段；"
      "股票日筆數不作決策門檻。「未顯著落後」不代表等效或非劣，移除前須預登錄"
      "可接受的非劣界線與固定檢視；本表僅為組成未控制的診斷。")
    w("")
    w("## ④ 族群層")
    w("")
    hit_all, hit_oos = dip_hit.get("全期", []), dip_hit.get("OOS", [])
    dip_baseline_pct = round(100 * mean(dip_base.get("全期", []))) if dip_base.get("全期") else 0
    w(f"- **med_dip 最高者領漲**命中率:全期 "
      + (f"{100*statistics.mean(hit_all):.0f}%(n={len(hit_all)},基準 {dip_baseline_pct}%)" if hit_all else "–")
      + ";OOS " + (f"{100*statistics.mean(hit_oos):.0f}%(n={len(hit_oos)})" if hit_oos else "–"))
    w("- 各 state 的族群前瞻超額(vs 全體中位):")
    w("")
    w("| state | n·全期 | 超額·全期 | n·OOS | 超額·OOS |")
    w("|---|---|---|---|---|")
    for s, buckets in sorted(
            state_x.items(), key=lambda kv: -(mean(kv[1].get("全期")) or -9)):
        av, ov = buckets.get("全期", []), buckets.get("OOS", [])
        w(f"| {s} | {len(av)} | {pctf(mean(av))} | {len(ov)} | {pctf(mean(ov))} |")
    w("")
    w("## ⑤ 市值公平性監測(同尺檢核)")
    w("")
    w("### 影子因子:原始 rs20 vs 風險調整 rs20/σ20(族群內 IC)")
    w("")
    w("| 因子 | 全期 | OOS | 修正 |")
    w("|---|---|---|---|")
    for key in ("rs20(原始)", "rs20/σ20(風險調整)"):
        cells = [fmt_ic(mean(ic_sz[key].get(b)), len(ic_sz[key].get(b, [])))
                 for b in ("全期", "OOS", "修正")]
        w(f"| {key} | " + " | ".join(cells) + " |")
    w("")
    w("> 換尺須先建立當時可見的市值版本與配對前瞻假說，再依固定檢視及成本契約驗收；"
      "期末市值切片、連續週報或未附配對 SE 的差異，不作調整依據。")
    w("")
    w("### tier 佔用率 by 族群內市值三分位")
    w("")
    w("| tier | 小·全期 | 中·全期 | 大·全期 | 小·OOS | 大·OOS |")
    w("|---|---|---|---|---|---|")
    def _occ(b, t_, tc):
        n = tszN[b].get(tc, 0)
        return f"{100*tsz[b][t_][tc]/n:.1f}%" if n else "–"
    for t_ in ("真強", "蓄勢·外資佈局", "真弱", "真弱·陷阱"):
        w(f"| {t_} | {_occ('全期', t_, '小')} | {_occ('全期', t_, '中')} | {_occ('全期', t_, '大')} | "
          f"{_occ('OOS', t_, '小')} | {_occ('OOS', t_, '大')} |")
    w("")
    w("> 真強的大/小佔用差若「持續」單邊擴大、且與當期領漲結構不符 → 檢查評分尺的市值傾斜。")
    w("")
    w("## ⑥ 觀察因子(Phase 4a:未計分,等 OOS 裁決歸宿)")
    w("")
    if obs is None or not any(ow[el] for el in OBS_FACTORS):
        w("- 尚無觀察因子資料(TDCC 需兩個週快照才有變化值;sbl 需先回補)。")
    else:
        w("來源:TDCC 股權分散(週頻,自 2026-07-03 起累積)、借券賣出餘額"
          "(日頻,有回補歷史)。兩者只有落在正式 as-seen 訊號快照的日期才計入 OOS。"
          "預期方向:大戶 chg 為正、people_chg 與 "
          "sbl_chg 為負;歸宿裁決條件見 WEEKLY_REVIEW §4-8。")
        w("")
        w("| 因子 | 族群內·全期 | 族群內·OOS | 族群內·修正 | 族群內·多頭 |")
        w("|---|---|---|---|---|")
        for el in OBS_FACTORS:
            cells = [fmt_ic(mean(ow[el].get(b)), len(ow[el].get(b, []))) for b in ("全期", "OOS", "修正", "多頭")]
            w(f"| {el} | " + " | ".join(cells) + " |")
            if el.startswith("tdcc_"):
                cells = [fmt_ic(mean(ow_wk[el].get(b)), len(ow_wk[el].get(b, [])))
                         for b in ("全期", "OOS", "修正", "多頭")]
                w("| ↳ 快照取樣版(裁決用) | " + " | ".join(cells) + " |")
        w("")
        w("- 與 fpct_chg20 共線性(逐日橫斷面 spearman 取中位;|ρ|≥0.7 = 疑為 s_foreign 慢版):")
        for el in ("tdcc_big400_chg", "sbl_chg10"):
            mi = statistics.median(ocol_in[el]) if ocol_in[el] else None
            mp = statistics.median(ocol_pool[el]) if ocol_pool[el] else None
            w(f"  - {el}:族群內 {fmt_ic(mi, len(ocol_in[el]))};混池 {fmt_ic(mp, len(ocol_pool[el]))}")
        w("")
        w("> TDCC 週頻 forward-fill 使日頻 IC 的 n 虛胖約 5 倍(同一快照重複取樣)——8 週後的歸宿裁決以「快照取樣版」為準。")
    w("")
    # ── ⑦ 元素邊際貢獻與訊號集中度(WEEKLY_REVIEW §4-7 單柱風險)────────
    # §① 給的是「每個元素單獨有多準」,回答不了「它在 composite 裡有沒有加值」。
    # 一個元素可以單獨 IC 為正,卻因為與其他元素近乎獨立又無訊號,在加權和裡稀釋掉
    # 唯一的訊號。這節用「移除後重算」量測邊際貢獻,並附不需前瞻報酬的結構指標。
    w("## ⑦ 元素邊際貢獻與訊號集中度(§4-7 單柱風險)")
    w("")
    w("移除某元素後重算 composite 的 IC —— 「該元素在加權和裡有沒有加值」,"
      "與 §① 的「單獨有多準」是不同問題。同一組格對照,故可直接相減。")
    w("")
    lo_shares = sig.variance_shares([[v2[d][s] for s in v2[d] if grp_of(d, s) == g]
                                     for d in dates if d in v2 for g in grps_on(d)]) or {}

    def comp_pair(weights, bucket_name):
        original_daily, alternative_daily, cells = {}, {}, 0
        for d in dates:
            if d not in v2 or bucket_name not in bucket(d):
                continue
            pairs = []
            for g in grps_on(d):
                sids = [s for s in v2[d] if grp_of(d, s) == g and fwd(d, s) is not None]
                pair = vm.paired_rank_ics(
                    {s: sig.composite_of(v2[d][s]) for s in sids},
                    {s: sig.composite_of(v2[d][s], weights) for s in sids},
                    {s: fwd(d, s) for s in sids})
                if pair is not None:
                    pairs.append(pair)
            if pairs:
                original_daily[d] = mean([p[0] for p in pairs])
                alternative_daily[d] = mean([p[1] for p in pairs])
                cells += len(pairs)
        delta = sci.paired_daily_difference(alternative_daily, original_daily, all_dates=dates)
        ds = sorted(delta)
        return sci.summarize([delta[d] for d in ds], F, ds, dates), cells

    w("| 移除的元素 | 權重 | 變異貢獻·全期 | 桶 | 配對 ΔIC ±SE (t) | 日數 | n/F | 區段 | 配對族群格 |")
    w("|---|---|---|---|---|---|---|---|---|")
    for el, wt in sorted(sig.WEIGHTS.items(), key=lambda kv: -kv[1]):
        if not wt:
            continue
        dropped = {k: (0.0 if k == el else v) for k, v in sig.WEIGHTS.items()}
        for b in ("全期", "OOS"):
            s, cells = comp_pair(dropped, b)
            share = lo_shares.get(el)
            prefix = f"| s_{el} | {wt:.1f} | " + (f"{share:.0%}" if share is not None else "–")
            w(prefix + f" | {b} | " + (f"{sci.fmt(s)} | {s['n_days']} | {s['eff_obs']:.1f} | {s['episodes']} | {cells} |"
                                       if s else "– | 0 | 0 | 0 | 0 |"))
    w("")
    w("> Δ 為正 = 移除該元素後 composite 變準,即它在加權和裡是淨負貢獻。"
      "兩邊 composite 都 round(…,2)，配對同日、同族群、同股票；任一邊零變異就整對剔除。"
      "這是未平滑的回溯消融診斷；即使輸入來自 OOS，也不是新權重策略的前瞻驗證，不能直接調權重。")
    w("")
    lead = max(lo_shares, key=lambda k: lo_shares[k]) if lo_shares else None
    if lead:
        w(f"### 結構指標(不需前瞻報酬 → 每日可由 `daily_brief.py` 監控)")
        w("")
        eff = sig.effective_factors(lo_shares)
        for label, only_snap in (("全期", False), ("OOS(as-seen 快照日)", True)):
            gs = [[v2[d][s] for s in v2[d] if grp_of(d, s) == g]
                  for d in dates if d in v2 and (not only_snap or d in snap_dates)
                  for g in grps_on(d)]
            r = sig.rank_rho(gs, lead)
            sh = sig.variance_shares(gs)
            e = sig.effective_factors(sh) if sh else None
            n_scored = len([k for k, v in sig.WEIGHTS.items() if v])
            w(f"- {label}:composite 排名 vs s_{lead} 排名 ρ 中位 "
              + (f"**{r:+.3f}**" if r is not None else "–")
              + ";有效因子數 " + (f"**{e:.2f}** / {n_scored}" if e is not None else "–"))
        w("")
        w(f"> 有效因子數 = 變異貢獻的倒 Herfindahl(1 = 完全單柱)。"
          f"警戒線 ρ>{sig.RHO_ALERT}、有效因子數<{sig.EFF_ALERT};"
          "越線只代表脆弱,不構成調旋鈕的理由。")
    w("")
    # ── ⑧ tier 持續性(結構指標第二組)────────────────────────────
    # §② 量的是「tier 對不對」,量不到「tier 撐多久」。若可交易 tier 的中位停留短於
    # 前瞻窗,照訊號進出就抓不到 §② 那個超額——量測窗與可用訊號長度不一致。
    w("## ⑧ tier 持續性與名單換手(結構指標,不需前瞻報酬)")
    w("")
    w("「每日幾檔變層」分不出震盪與單向遷移,故量停留天數、震盪率、名單換手。"
      f"基礎為 daily_scores(最新規則重算歷史)——as-seen 快照目前僅 {n_oos} 日,"
      "不足以測停留;累積足夠後應改以 as-seen 為準。")
    w("")
    ch = sig.churn_summary(sig.tier_sequences(con), dates, horizon=F)
    if not ch:
        w("- 資料不足。")
    else:
        w("| tier | 完整區段數 | 中位停留 | 名單平均檔數 | 全量換手需時 | 年化換手 |")
        w("|---|---|---|---|---|---|")
        for t in sorted(ch["dwell"], key=lambda k: -ch["dwell_n"].get(k, 0)):
            tv = ch["turnover"].get(t)
            cells = (f"{tv['avg_n']:.1f} | {tv['full_turn_days']:.1f} 交易日 | "
                     f"{tv['turns_per_year']:.0f} 次/年"
                     if tv and tv["full_turn_days"] else "– | – | –")
            w(f"| {t} | {ch['dwell_n'][t]} | {ch['dwell'][t]:.0f} 日 | {cells} |")
        w("")
        back, total, rate = ch["round_trip"]
        w(f"- **震盪率**:{total} 次變動中,{sig.ROUND_TRIP_WINDOW} 個交易日內又變回原 tier 的有 "
          + (f"**{back} 次({rate:.0%})**" if rate is not None else "–")
          + ";其餘為單向遷移。")
        if ch["short_vs_horizon"]:
            names = "、".join(f"{t} {m:.0f} 日" for t, m in ch["short_vs_horizon"])
            w(f"- ⚠ **停留短於量測窗**:{names},皆 < 前瞻 {F} 日。"
              "照 tier 進出的實際持有期比 §② 的量測視窗短,兩者不是同一件事"
              "(見 WEEKLY_REVIEW §4-10)。")
        w("")
        w("> 中位停留排除右截尾的尾段(只看到一半的區段當成完整會低估);"
          "排除本身也略偏短,兩種偏誤同向,故此值宜視為停留天數的下限。")
    w("")
    # ── ⑨ 判讀強度 ────────────────────────────────────────────────
    # 2026-07-26 對抗性審查的結論:在此之前報告只有點估計與 n=格數,沒有任何誤差量。
    # 補算後三個候選策略的全期 IC(+0.021/+0.034/+0.040)t 值全部 <2——先前那些
    # 「哪個比較好」的比較,比的是三個統計上等於零的數字。
    w("## ⑨ 判讀強度(標準誤 / 獨立觀測 / episode)")
    w("")
    w(f"格數(date×group)**不是**獨立樣本:前瞻 {F} 日的窗互相重疊,日 IC 高度自相關。"
      f"下表先把同一天各族群的 IC 收斂成「每日一個數」,再用 Newey-West"
      f"(lag={sci.overlap_lag(F)})估標準誤。")
    w("")
    w("| 因子 | 桶 | 日均 IC ±NW SE (t) | 交易日 | n/F（啟發式） | 連續區段 | 判讀 |")
    w("|---|---|---|---|---|---|---|")
    for el in ELEMENTS:
        for b in ("全期", "OOS", "修正", "多頭"):
            by_d = wg_by_date[el].get(b) or {}
            if not by_d:
                continue
            ds = sorted(by_d)
            s = sci.summarize([mean(by_d[d]) for d in ds], F, ds, dates)
            if not s:
                continue
            w(f"| {el} | {b} | {sci.fmt(s)} | {s['n_days']} | **{s['eff_obs']:.1f}** | "
              f"{s['episodes']} | {sci.verdict(s)} |")
    ac_days = sorted(wg_by_date['composite_s'].get('全期') or {})
    ac = sci.autocorr1([mean(wg_by_date['composite_s']['全期'][d]) for d in ac_days],
                      dates_used=ac_days, all_dates=dates)
    if ac is not None:
        w("")
        w(f"- 日 IC 序列 lag-1 自相關 = **{ac:+.2f}**——這就是不能用一般標準誤的原因。")
    w(f"- 重疊窗有效樣本尺度 n/F = 交易日數 ÷ {F}。{n_oos_mature} 個成熟 OOS 日，"
      f"n/F={sci.effective_obs(n_oos_mature, F):.1f}；這是啟發式，沒有證明樣本獨立。"
      "HAC 依完整交易日距離加權，缺值／regime 缺口不壓縮成相鄰日。")
    w("- 連續區段 = 該桶的交易日切成幾段連續期間。修正桶若只來自少數幾段大跌,"
      "「修正期有效」講的是那幾個事件,不是規律。")
    w("")
    w("> **規矩**:沒有標準誤與區段數的數字,不得作為調旋鈕的依據——"
      "未通過分級門檻不判定方向；分級門檻也不等於多重比較或連續檢視的錯誤率保證。")
    w("")
    w("### tier、cohort 與族群命中的日聚合不確定性")
    w("")
    w("| 指標（百分點） | 桶 | 日均值／配對差 ±SE (t) | 日數 | n/F | 區段 | 判讀 |")
    w("|---|---|---|---|---|---|---|")
    inference_series = {f"tier {k}": {d: mean(v) for d, v in by_day.items()}
                        for k, by_day in tier_daily.items()}
    pass_daily = {d: mean(v) for d, v in cohort_daily["抗跌≥0(放行)"].items()}
    blocked_daily = {d: mean(v) for d, v in cohort_daily["領跌<0(擋下)"].items()}
    inference_series["cohort 擋下−放行"] = sci.paired_daily_difference(
        blocked_daily, pass_daily, all_dates=dates)
    inference_series["med_dip 命中−當日隨機基準"] = dip_delta_daily
    for label, series in inference_series.items():
        for b in ("全期", "OOS"):
            ds = sorted(d for d in series if b in bucket(d))
            s = sci.summarize([series[d] for d in ds], F, ds, dates)
            w(f"| {label} | {b} | " + (f"{sci.fmt(s)} | {s['n_days']} | {s['eff_obs']:.1f} | {s['episodes']} | {sci.verdict(s)} |"
                                       if s else "– | 0 | 0 | 0 | 尚無成熟資料 |"))
    w("> 每日先等權聚合股票，再跨日估 SE；與 §②③ 股票日加權的描述均值不同。"
      "cohort 只配對兩邊皆有值的同日，沒有控制組別組成，不是濾網因果效果。"
      "med_dip 同分領先族群等權分配；報酬領先平手的隨機基準 = 領先族群數／當日族群數。")
    w("")
    # ── ⑩ 淨成本下限 ──────────────────────────────────────────────
    # §①~⑨ 量的全是「毛」訊號品質,且用 close(d) → close(d+F)。但訊號在台北 18:07
    # 之後才算出來,**close(d) 買不到**;而 §⑧ 顯示真強中位停留只有 4~5 日,
    # 照 tier 進出的年化換手上百次。這節把兩件事都算進去:進出各延一天到隔日開盤,
    # 再扣來回成本,看還剩什麼。
    w("## ⑩ 淨成本下限(可成交價 + 交易成本)")
    w("")
    w(f"訊號 18:07 後才產出 → **close(d) 買不到**,以下一律用**隔日開盤**進出"
      f"(還原開盤 = 原始開盤 × 還原收盤/原始收盤)。"
      f"來回成本 **{COST_ROUND_TRIP:.3f}%**(手續費 0.1425%×2 + 證交稅 0.3%);"
      f"6 折手續費為 {COST_DISCOUNTED:.3f}%。")
    w("OOS 只含現行 score spec 的首次、及時正式快照；IS 包含舊版快照，重算桶沒有可用的"
      "現行正式快照，兩者只供歷史診斷。價格使用目前還原歷史，未建模滑價、成交容量或漲跌停無法成交。")
    w("")
    # 還原開盤(price_adj 只存 close,係數逐日逐股相同)
    adj_o = {}
    for r in con.execute("""SELECT p.date, p.stock_id, p.open, p.close, a.close AS ac
                            FROM price p JOIN price_adj a
                              ON a.date=p.date AND a.stock_id=p.stock_id"""):
        if r["open"] and r["close"] and r["ac"]:
            adj_o[(r["date"], r["stock_id"])] = r["open"] * (r["ac"] / r["close"])

    def shift(d, n):
        i = didx.get(d)
        return dates[i + n] if (i is not None and 0 <= i + n < len(dates)) else None

    def oret(s, d0, d1):
        a, b = adj_o.get((d0, s)), adj_o.get((d1, s))
        return (b / a - 1) if (a and b) else None

    # (A) 執行時差:同一個 composite_s,只換報酬定義
    w("### A 執行時差:換成可成交的報酬定義後,毛 IC 變多少")
    w("")
    w("| 報酬定義 | 桶 | 日均 IC ±NW SE (t) | 交易日 | n/F | 區段 |")
    w("|---|---|---|---|---|---|")
    for label, n0, n1, use_open in (
            (f"close(d) → close(d+{F})  §① 現行定義(**買不到**)", 0, F, False),
            (f"open(d+1) → open(d+1+{F})  隔日開盤進出(可成交)", 1, 1 + F, True)):
        by_d = {}
        for d in dates:
            if d not in v2:
                continue
            d0, d1 = shift(d, n0), shift(d, n1)
            if not d0 or not d1:
                continue
            v = []
            for g in grps_on(d):
                sids = [s for s in v2[d] if grp_of(d, s) == g]
                rr = {s: (oret(s, d0, d1) if use_open
                          else ((cadj.get((d1, s)) / cadj[(d0, s)] - 1)
                                if cadj.get((d1, s)) and cadj.get((d0, s)) else None))
                      for s in sids}
                ok = [s for s in sids if rr[s] is not None]
                if len(ok) < 6:
                    continue
                ic = spearman([v2[d][s]["composite_s"] for s in ok], [rr[s] for s in ok])
                if ic is not None:
                    v.append(ic)
            if v:
                by_d[d] = mean(v)
        for b in ("OOS", "IS", "重算"):
            ds = sorted(d for d in by_d if b in bucket(d))
            s = sci.summarize([by_d[d] for d in ds], F, ds, dates)
            w(f"| {label} | {b} | " + (f"{sci.fmt(s)} | {s['n_days']} | {s['eff_obs']:.1f} | {s['episodes']} |"
                                       if s else "– | 0 | 0 | 0 |"))
    w("")

    # (B) 優勢是否藏在買不到的隔夜跳空
    gp = {}
    for d in dates:
        if d not in v2:
            continue
        d1 = shift(d, 1)
        if not d1:
            continue
        v = []
        for g in grps_on(d):
            sids = [s for s in v2[d] if grp_of(d, s) == g
                    and cadj.get((d, s)) and adj_o.get((d1, s))]
            if len(sids) < 6:
                continue
            ic = spearman([v2[d][s]["composite_s"] for s in sids],
                          [adj_o[(d1, s)] / cadj[(d, s)] - 1 for s in sids])
            if ic is not None:
                v.append(ic)
        if v:
            gp[d] = mean(v)
    for b in ("OOS", "IS", "重算"):
        ds = sorted(d for d in gp if b in bucket(d))
        # One-day returns may still be serially correlated; retain the primary
        # validation bandwidth instead of assuming lag zero implies independence.
        sg = sci.summarize([gp[d] for d in ds], F, ds, dates)
        if sg:
            w(f"- **B 隔夜跳空·{b}**:族群內 IC {sci.fmt(sg)}；日數 {sg['n_days']}，"
              f"n/F={sg['eff_obs']:.1f}，區段 {sg['episodes']}；HAC lag={sci.overlap_lag(F)}。")
    w("")

    # (C) 固定持有期的淨超額(先按日聚合再 NW,避免同股連續日重複計入)
    w(f"### C 固定持有期的淨超額(vs 族群中位,已扣 {COST_ROUND_TRIP:.3f}%)")
    w("")
    w("| 進場層 | 固定持有 | 桶 | 交易日 | n/H | 區段 | 淨超額 ±NW SE (t) | 排除股票日／選中股票日 |")
    w("|---|---|---|---|---|---|---|---|")
    for tier_name in NET_TIERS:
        for H in NET_HOLD_DAYS:
            daily, coverage = vm.fixed_hold_net_series(v2, dates, adj_o, grp_of,
                                                       tier_name, H, COST_ROUND_TRIP)
            for b in ("OOS", "IS", "重算"):
                ds = sorted(d for d in daily if b in bucket(d))
                s = sci.summarize([daily[d] for d in ds], H, ds, dates)
                selected = sum(v['selected'] for d, v in coverage.items() if b in bucket(d))
                excluded = sum(v['excluded'] for d, v in coverage.items() if b in bucket(d))
                w(f"| {tier_name} | {H} 日 | {b} | "
                  + (f"{s['n_days']} | {s['eff_obs']:.1f} | {s['episodes']} | {sci.fmt(s)} | " if s
                     else "0 | 0 | 0 | – | ") + f"{excluded}/{selected} |")
    w("")
    w("> **怎麼讀**:進出各延一天不會縮短持有期。3／5／10／20 日是固定持有的敏感度，"
      "都不等於依 tier 進出的策略。這是每日股票 cohort 的淨超額，基準為未扣成本的"
      "排除自身族群中位數；中位數不是可持有投組，本表也不是 NAV。"
      "正點估計或單一 t 門檻不證明可交易獲利；升格仍需預登錄換手、容量、滑價與成本驗證。")
    w("")
    # ── ⑪ 事先登錄的假設 ──────────────────────────────────────────
    # 「多分析師比勝率」在統計上做不到:依實測變異外推,分辨兩個正交策略真差 ΔIC=0.02
    # 需約 2.3 年。所以登錄的主角不是策略名單,而是**明確、可證偽、有放棄條件的假設**。
    # 規格與評估函式一起雜湊(spec_sha),改任一邊即視為新假設、時鐘重新起算。
    w("## ⑪ 事先登錄的假設(OOS 時鐘自登錄日起算)")
    w("")
    hctx = {
        "dates": dates, "scores": {d: v2[d] for d in v2},
        "groups": tuple(sorted(set(GRPS) | {g for gs in snap_grps.values() for g in gs})),
        "grp_of": grp_of, "shift": shift, "oret": oret,
    }
    for h in hyp.REGISTRY:
        digest = hyp.spec_digest(h)
        drift = "" if digest == h["spec_sha"] else f" ⚠ **規格已被改動**(現 `{digest}`)"
        if drift:
            review_integrity_errors.append(f"{h['id']} spec mismatch: {digest} != {h['spec_sha']}")
        w(f"### {h['id']} {h['name']}(登錄 {h['registered']},`spec_sha` `{h['spec_sha']}`){drift}")
        w("")
        w(f"- **白話**:{h['plain']}")
        w(f"- **事先宣告的方向**:{'正' if h['direction'] == 'positive' else '負'}"
          f";持有 {h['hold_days']} 日;主要判準 = 日聚合差的 Newey-West t 值")
        w(f"- **成功條件**:{h['success']}")
        w(f"- **放棄條件**:{h['abandon']}")
        pr = h["prior_is"]
        w(f"- **登錄時的 in-sample 值**:{pr['value_pct']:+.3f}% ±{pr['se_pct']:.3f}% "
          f"(t={pr['t']:+.1f})——{pr['note']}")
        w("")
        w("| 樣本 | 日聚合差 ±NW SE (t) | 交易日 | n/H（啟發式） | 依宣告條件的狀態 |")
        w("|---|---|---|---|---|")
        for label, flt in (("OOS(as-seen 快照日,登錄後)",
                            {d for d in snap_dates if d >= h["registered"]}),
                           ("全期(含 in-sample,僅供背景)", None)):
            s = hyp.evaluate(h, hctx, flt)
            if not s:
                w(f"| {label} | – | 0 | 0.0 | 尚無資料 |")
                continue
            st = ("規格漂移，不判定" if drift else
                  hyp.status(h, s) if flt is not None else "(背景值,不判定)")
            w(f"| {label} | {sci.fmt(s)} | {s['n_days']} | **{s['eff_obs']:.1f}** | {st} |")
        w("")
    w("> **為什麼登錄假設而不是登錄策略名單**:依實測變異外推,要分辨兩個正交策略的真實"
      "IC 差 0.02 需約 **2.3 年**;能快速分勝負的配對(ρ≈0.86)恰好是冗餘的。"
      "與其比一組分不出高下的名次,不如驗一個方向、門檻、放棄條件都事先寫死的假設。")
    w("")
    w("> **紀律**:`spec_sha` 覆蓋規格欄位與評估函式原始碼。要修操作定義就登錄新假設、"
      "OOS 時鐘重新起算——不可原地改規格再引用舊資料。登錄時的 in-sample 值只記錄出身,"
      "**登錄後不得當證據引用**。")
    w("")
    # ── ⑫ 多視角與 challenger ────────────────────────────────────
    w(f"## ⑫ 多視角排名與 challenger(現行 spec 登錄 {rv.REGISTERED_AT[:10]})")
    w("")
    w("> A/B/C/D 是回答不同問題的觀察層，不比『哪位分析師最準』；只有 C1/C2/C3 與正式"
      "Champion 在完全相同的 as-seen 日、族群與前瞻窗下比較。共識／Pareto 不作第五個分數。")
    w("")
    drift = "" if not ranking_specs or ranking_specs == {rv.SPEC_SHA} else (
        " ⚠ **快照含不同 spec_sha，必須分版評估**")
    w(f"- 現行 ranking spec:`{rv.SPEC_SHA}`{drift}")
    w(f"- tie policy:{rv.RANKING_CONTRACT['tie_policy']}；production 權重維持，tier 同分邊界規則另版。")
    w(f"- 現行 spec 已有正式快照 {len(ranking_snapshots)} 日；前瞻 {F} 日成熟 "
      f"{sum(1 for d in ranking_snapshots if d in didx and didx[d] + F < len(dates))} 日。")
    w("")
    w("| 排名 | OOS 日聚合 rank-IC ±NW SE (t) | 交易日 | n/F（啟發式） | 判定 |")
    w("|---|---|---|---|---|")
    ranking_columns = [
        ("champion_pct", "Champion（tie-safe 顯示秩）"),
        ("lens_a", "A 領先／進攻（觀察）"),
        ("lens_b", "B 風險／懷疑（觀察）"),
        ("lens_c", "C 籌碼／偵察（觀察）"),
        ("lens_d", "D 基本面／全局（觀察）"),
        ("shadow_vol0", "C1 量能權重歸零"),
        ("shadow_price10", "C2 價格權重降至1.0"),
        ("shadow_resil05", "C3 抗跌權重降至0.5"),
    ]
    ranking_daily = {}
    for column, label in ranking_columns:
        daily_by_date = {}
        for date_ in sorted(ranking_snapshots):
            if date_ not in didx or didx[date_] + F >= len(dates):
                continue
            group_ics = []
            for group in grps_on(date_):
                sids = [sid for sid, row in ranking_snapshots[date_].items()
                        if row["grp"] == group and row[column] is not None
                        and fwd(date_, sid) is not None]
                value = spearman(
                    [ranking_snapshots[date_][sid][column] for sid in sids],
                    [fwd(date_, sid) for sid in sids], minn=6)
                if value is not None:
                    group_ics.append(value)
            if group_ics:
                daily_by_date[date_] = statistics.mean(group_ics)
        ranking_daily[column] = daily_by_date
        used_dates = sorted(daily_by_date)
        daily_values = [daily_by_date[date_] for date_ in used_dates]
        summary = sci.summarize(
            daily_values, F, dates_used=used_dates, all_dates=dates)
        if not summary:
            w(f"| {label} | – | 0 | 0.0 | 尚無成熟資料 |")
        else:
            w(f"| {label} | {sci.fmt(summary)} | {summary['n_days']} | "
              f"**{summary['eff_obs']:.1f}** | {sci.verdict(summary)} |")
    w("")
    w("### Challenger 相對 Champion 的同日配對差")
    w("")
    w("> 正值代表 challenger 的日聚合 rank-IC 高於 Champion；在每一天先配對同族群、"
      "同股票集合，雙邊皆有變異才納入，再等權聚合族群；不能僅配對日期。")
    w("")
    w("| Challenger − Champion | 配對 Δrank-IC ±NW SE (t) | 交易日 | n/F（啟發式） | 區段 | 治理狀態 |")
    w("|---|---|---|---|---|---|")
    for column, label in (("shadow_vol0", "C1 量能權重歸零"),
                          ("shadow_price10", "C2 價格權重降至1.0"),
                          ("shadow_resil05", "C3 抗跌權重降至0.5")):
        paired_daily = {}
        for d, rows in sorted(ranking_snapshots.items()):
            group_deltas = []
            for group in sorted({r['grp'] for r in rows.values()}):
                group_rows = {s: r for s, r in rows.items() if r['grp'] == group}
                pair = vm.paired_rank_ics(
                    {s: r['champion_pct'] for s, r in group_rows.items()},
                    {s: r[column] for s, r in group_rows.items()},
                    {s: fwd(d, s) for s in group_rows})
                if pair is not None:
                    group_deltas.append(pair[1] - pair[0])
            if group_deltas:
                paired_daily[d] = mean(group_deltas)
        common_dates = sorted(paired_daily)
        delta = [paired_daily[d] for d in common_dates]
        summary = sci.summarize(delta, F, dates_used=common_dates, all_dates=dates)
        if not summary:
            w(f"| {label} | – | 0 | 0.0 | 0 | 尚無成熟配對資料 |")
        else:
            threshold = sci.t_threshold(summary["eff_obs"])
            if summary["eff_obs"] < 10:
                status = "累積中（研究門檻 n/F ≥10）"
            elif summary["t"] is None:
                status = "樣本不足"
            elif summary["t"] >= threshold:
                status = "達探索門檻；固定檢視、多重比較校準及 tier／成本驗證前不得採用"
            elif summary["t"] <= -threshold:
                status = "探索性反向；於預定檢視點複核，不按每週偷看裁決"
            else:
                status = f"與 Champion 無法分辨（門檻 {threshold:.1f}）"
            w(f"| {label} | {sci.fmt(summary)} | {summary['n_days']} | "
              f"**{summary['eff_obs']:.1f}** | {summary['episodes']} | {status} |")
        fixed_reviews = {}
        if F == vp.HORIZON:
            sources = hashlib.sha256()
            for source_path in (__file__, sci.__file__, sig.__file__, vm.__file__, vp.__file__):
                with open(source_path, 'rb') as source_file:
                    sources.update(os.path.basename(source_path).encode('ascii'))
                    sources.update(source_file.read().replace(b'\r\n', b'\n'))
            import score
            context = {'series_id': column, 'score_spec_sha': score.score_spec_digest(),
                       'ranking_spec_sha': rv.SPEC_SHA, 'protocol_version': vp.PROTOCOL_VERSION,
                       'source_sha': sources.hexdigest(), 'snapshot_ids': snap_runs}
            fixed_reviews = vp.fixed_review_records(
                paired_daily, dates, F, context,
                os.path.join(args.reports, 'validation_reviews', vp.PROTOCOL_VERSION))
        for n, record in fixed_reviews.items():
            if record['drift'] or not record['integrity_ok']:
                review_integrity_errors.append(f"{column}/{n}: {record['drift_reasons']}")
                w(f"| {label} 固定前 {n} 配對日 | ⚠ 封存輸入漂移／完整性錯誤 | – | – | – | 停止裁決，保留原帳本 |")
                continue
            fixed = record['summary']
            w(f"| {label} 固定前 {n} 配對日 | {sci.fmt(fixed)} | {n} | "
              f"{fixed['eff_obs']:.1f} | {fixed['episodes']} | 封存 {record['first_date']}～{record['last_date']}；不能自動採用 |")
    if F != vp.HORIZON:
        w(f"> 本次 F={F} 為視窗敏感度；不產生固定主檢視，不能替代 F={vp.HORIZON} 的預登錄研究。")
    w("")
    w("> **裁決規則**:C1/C2/C3 均為看過既有資料後提出；本版只認 2026-10-09 後同 spec 的"
      "append-only 快照。配對差在 n/F <10 或未通過分級 t 門檻時，"
      "不得以點估計大小更換 Champion；即使通過，也只取得進入 tier／成本預登錄驗證的資格，"
      "不會自動改 production。正式檢視依 STRATEGY_VALIDATION_PROTOCOL.md 的固定樣本節點，"
      "週度數字不視為新的一次獨立驗證。D 只使用 first-seen ledger 可證明當時已知的資料。")
    w("")
    w("## 判讀警語")
    w("")
    w(f"- {IS_CUTOFF} 前屬 in-sample;cutoff 後若沒有正式快照也只是 restated history。"
      "評判只看 as-seen OOS 欄。")
    w("- 前瞻視窗重疊 → 顯著性高估;每次檢視最多調 1~2 個旋鈕,調完記錄於 commit。")
    w("- 警告類 tier(強但過熱/陷阱)需經歷完整漲跌循環才可信(主升段樣本中曾為反指標)。")

    os.makedirs(args.reports, exist_ok=True)
    path = os.path.join(args.reports, f"validate_{last}.md")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(L) + "\n")
    if review_integrity_errors:
        raise RuntimeError("驗證規格或固定檢視帳本不可靜默改寫：" + '; '.join(review_integrity_errors))

    # console 摘要
    print(f"報告已寫入 {path}\n")
    print(f"覆蓋 {dates[0]}~{last}({len(dates)}日);as-seen OOS {n_oos} 日,成熟 {n_oos_mature} 日")
    print(f"composite_s 族群內 IC:全期 {fmt_ic(mean(wg['composite_s'].get('全期')))}"
          f",OOS {fmt_ic(mean(wg['composite_s'].get('OOS')))}")
    if v1:
        print(f"v1 composite 族群內 IC:全期 {fmt_ic(mean(wg['v1_composite'].get('全期')))}")
    if hit_all:
        print(f"med_dip 領漲命中:全期 {100*statistics.mean(hit_all):.0f}%(基準{dip_baseline_pct}%)")
    ca, cb = cohort["抗跌≥0(放行)"].get("全期", []), cohort["領跌<0(擋下)"].get("全期", [])
    if ca and cb:
        print(f"蓄勢濾網 cohort:放行 {mean(ca)*100:+.2f}%(n={len(ca)}) vs 擋下 {mean(cb)*100:+.2f}%(n={len(cb)})")
    print(f"影子因子:rs20 {fmt_ic(mean(ic_sz['rs20(原始)'].get('全期')))} vs "
          f"rs20/σ20 {fmt_ic(mean(ic_sz['rs20/σ20(風險調整)'].get('全期')))}")
    n_all = tszN["全期"]
    if n_all.get("小") and n_all.get("大"):
        print(f"真強佔用(小/大):{100*tsz['全期']['真強']['小']/n_all['小']:.1f}% / "
              f"{100*tsz['全期']['真強']['大']/n_all['大']:.1f}%")
    if obs is not None and any(ow[el] for el in OBS_FACTORS):
        print(f"觀察因子(§⑥):sbl_chg10 族群內全期 {fmt_ic(mean(ow['sbl_chg10'].get('全期')))};"
              f"tdcc_big400_chg 取樣版 OOS {fmt_ic(mean(ow_wk['tdcc_big400_chg'].get('OOS')))}")
    con.close()


if __name__ == "__main__":
    main()
