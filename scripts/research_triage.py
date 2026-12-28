"""Dated child-level research routing. Never writes claims, parent results or clocks."""
import collections
import json
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1] / "notes"
DIR = ROOT / "research_triage"
DAY = "2026-12-28"
BASE = ROOT / "research_parts" / (DAY + "-01.json")
PHASES = ("AIXH", "R", "WB", "PJF")
LIVE = 3
REASONS = {
    "A": "內文已證實",
    "R": "查錯入口或查閱不完整",
    "W": "有具體里程碑",
    "P": "上游未對上",
    "I": "多個對象或結果混在一起",
    "X": "分母或驗證對象錯位",
    "H": "歷史假說到期",
    "B": "尚缺獨立方或同案文件",
    "J": "內部技術或交易細節",
    "F": "財務未分拆"
}


def read(path):
    return json.loads(path.read_text(encoding="utf8"))


def plan():
    initial = {(g["topic"], p["id"]): (g, p) for g in read(BASE)
               for p in g["parts"] if p["state"] == "待驗證"}
    cohort = read(DIR / "cohort.json")
    if (len(initial) != 183 or len(cohort) != 183
            or {(r["topic"], r["id"]) for r in cohort} != initial.keys()):
        raise ValueError("分流必須逐一對應原待驗項目")
    data = {}
    for tier in range(LIVE + 1):
        batch = read(DIR / f"p{tier}.json")
        if [r["rank"] for r in batch] != [r["rank"] for r in cohort if r["tier"] == tier]:
            raise ValueError(f"P{tier} 順序或範圍不符")
        data.update({r["rank"]: r for r in batch})
    for i, r in enumerate(cohort, 1):
        if (r["rank"] != i or r["tier"] != sum(i > n for n in (41, 58, 89))
                or r["type"] not in set(PHASES[r["tier"]])):
            raise ValueError(f"分流順位或原因不符：{i}")
        g, p = initial[r["topic"], r["id"]]
        yield dict(r, old=p["state"], test=p["test"], reason=REASONS[r["type"]],
                   originalReview=g["review"]), data.get(i)


def redesign(row, rule, topic):
    mode, tests = rule["rule"], rule["tests"]
    options = {"A": {"既有"}, "I": {"且", "或", "分案"}, "X": {"對齊"}, "H": {"裁決", "封存"}}
    if (mode not in options[row["type"]] or len(tests) != (2 if row["type"] == "I" else 1)
            or not all(t.strip() for t in tests) or len(set(tests)) != len(tests)):
        raise ValueError("缺獨立判準：" + str(row["rank"]))
    row.update(rule=mode, steps=tests, state={"且": "分開查・且", "或": "分開查・或",
               "分案": "按案查", "對齊": "待同口徑", "封存": "歷史未決",
               "裁決": "人工裁決", "既有": "原件待重核"}[mode], active=mode == "裁決")
    if mode != "既有":
        return
    claim = next((c for c in topic["claims"] if c["claim_id"] == rule["claim"]), None)
    refs = {s["source_id"]: s for s in topic["sources"] if s["status"] == "active"}
    if (not claim or claim["label"] != "verified" or claim["status"] != "active"
            or claim["contrary_source_ids"] or not rule["refs"]
            or not set(rule["refs"]) <= set(claim["supporting_source_ids"]) & refs.keys()):
        row.update(active=True, steps=["引用異動，回原文重核。"])
        return
    row.update(state="已核既有事實", claim=rule["claim"], routes=[
        dict(url=refs[k]["url"], status=k, locator=refs[k]["published_at"] + " " + refs[k]["locator"])
        for k in rule["refs"]])


def paired(row, rule):
    routes = rule["routes"]
    if (len(routes) != 2 or len({s["url"] for s in routes}) != 2
            or not rule["next"].strip() or not rule["finding"].strip()):
        raise ValueError("分別記錄兩份對口原件與下一步")
    for s in routes:
        url = urlsplit(s["url"])
        if (url.scheme != "https" or not url.hostname or url.username or url.password
                or not s["locator"].strip() or s["status"] not in {"已讀", "部分", "受阻"}):
            raise ValueError("取證狀態或定位不明")
    blocked = any(s["status"] != "已讀" for s in routes)
    state = "補查原件" if blocked else "個案稅號已定位" if rule.get("case") else "兩件未對齊"
    row.update(state=state, active=blocked, routes=routes,
               steps=[rule["finding"], "再查：" + rule["next"]])


def milestone(row, rule, today):
    row.update(state="待同案文件", steps=[rule["next"]])
    if row["type"] == "B":
        if "end" in rule:
            raise ValueError("不可虛設買方放行日")
        return
    end = date.fromisoformat(rule["end"]).isoformat()
    if not rule["url"].startswith("https://") or not rule["locator"].strip():
        raise ValueError("里程碑須有發布依據")
    target = "起產目標" if rule["direct"] else "前置目標"
    row.update(end=end, active=today > end, state="窗口後補核" if today > end else "待" + target,
               routes=[dict(status=target, url=rule["url"], locator=rule["locator"])])
    row["steps"].append(f"{end} 為窗口末日，非已發生。提前公告即查，期後無結果不判失敗。")


def expired_pair(report, stamp, url):
    """Require both original transitions; a missed deadline alone cannot close an action."""
    if not report or report["quality_invalid"]:
        return False
    resolved = set()
    for h in report["hypotheses"]:
        history = [t for t in h["transitions"] if t["date"] <= stamp]
        if len(history) < 2:
            continue
        first, last = history[0], history[-1]
        if (first["to"] == "open" and first["review_due"] == "2026-08-31" < stamp
                and last["date"] == stamp and last["to"] == "expired_unresolved"
                and last["evidence_published_at"] <= first["review_due"] and url in last["evidence"]):
            resolved.add(h["id"])
    return {"H1", "H2"} <= resolved


def signals(rows, today, directory=None):
    """Queue only. No event, including a closure, can confirm a proposition."""
    directory = directory or DIR / "events"
    lookup = {r["rank"]: r for r in rows}
    for path in sorted(directory.glob("*.json")):
        stamp = date.fromisoformat(path.name[:10]).isoformat()
        if stamp > today:
            continue
        seen = set()
        for e in read(path):
            key = e["rank"]
            r = lookup[key]
            action = e["action"]
            if (key in seen or stamp < DAY or (e["topic"], e["id"]) != (r["topic"], r["id"])
                    or action not in {"新線索", "反證線索", "查無新增", "未能取件", "期限裁決"}
                    or not e["locator"].strip() or not e["url"].startswith("https://")
                    or not urlsplit(e["url"]).hostname or urlsplit(e["url"]).username):
                raise ValueError("無效的分流事件：" + str(key))
            seen.add(key)
            if stamp < r["checked"]:
                continue
            if action == "期限裁決":
                if key != 11:
                    raise ValueError("裁決與原假說不符")
                if r["state"] != "人工裁決":
                    continue
                import leading_hypotheses
                report = leading_hypotheses.load_reports().get("8261")
                if not expired_pair(report, stamp, e["url"]):
                    continue
                r.update(state="歷史未決", active=False, locked=False, checked=stamp,
                         steps=["富鼎 H1、H2 原期限未決結案。AI 專屬收入仍待公司另行分拆。"],
                         routes=[dict(status=stamp + " " + action, locator=e["locator"], url=e["url"])])
                continue
            if action == "查無新增" and r.get("locked"):
                if r.get("counter"):
                    raise ValueError("無新證據不能解除反證")
                continue  # Later parent/claim drift takes priority over an older receipt.
            if action == "查無新增" and stamp <= r.get("end", "") < today:
                continue
            if action == "反證線索":
                r.update(locked=True, counter=True)
            r.update(active=action != "查無新增", state=action, checked=stamp, lastChecked=stamp)
            r.setdefault("routes", []).append(dict(status=stamp + " " + action,
                                                   locator=e["locator"], url=e["url"]))



def conditional(row, rule):
    needs = rule.get("needs", [])
    if (bool(needs) != (row["type"] == "P") or not rule["next"].strip()
            or any(not 0 < i < row["rank"] for i in needs)):
        raise ValueError("前置須指向較早的明確問題")
    row.update(needs=needs, state={"P": "待前置", "J": "待技術或合約披露",
                                   "F": "待財務分拆"}[row["type"]], steps=[rule["next"]])
    if needs:
        row["steps"].append("先查 " + "、".join(f"#{i}" for i in needs) + "；不代替本項查核。")


def dependencies(rows):
    lookup = {r["rank"]: r for r in rows}
    for r in rows:
        if not r.get("needs"):
            continue
        upstream = [lookup[i] for i in r["needs"]]
        if any(u["topic"] != r["topic"] for u in upstream):
            raise ValueError("前置不得借用其他主題")
        if (r["state"] in {"待前置", "查無新增"}
                and all(u["state"] in {"新紀錄・有依據", "已核既有事實"} for u in upstream)
                and max(u["checked"] for u in upstream) > r.get("lastChecked", DAY)):
            r.update(active=True, state="前置已齊・待核")



def evaluate(topics, checks, today):
    if today < DAY:
        return []
    by_id = {t["topic_id"]: t for t in topics}
    tasks = {(key, task["monitor"]): task for key, group in checks["rows"].items()
             for task in group if "split" in task}
    rows = []
    for row, rule in plan():
        task = tasks[row["topic"], row["id"].split(".")[0]]
        split = task["split"]
        part = next(p for p in split["parts"] if p["id"] == row["id"])
        if part["test"] != row["test"]:
            raise ValueError("分項不可更換原問題")
        row.update(state="尚未分流", active=False, due=task["due"], steps=[])
        if rule:
            if row["tier"] == 0:
                redesign(row, rule, by_id[row["topic"]])
            elif row["tier"] == 1:
                paired(row, rule)
            elif row["tier"] == 2:
                milestone(row, rule, today)
            else:
                conditional(row, rule)
            if split["review"] != task["review"]:
                row.update(state="母項已改版", active=True, steps=["核對新版與分項引用。"])
                row.pop("routes", None)
            elif part["state"] != row["old"]:
                row.update(state="新紀錄・" + part["state"], active=part["state"] == "遭反證",
                           steps=[split["reason"]], routes=[])
                if part.get("source"):
                    row["routes"] = [dict(split["sources"][part["source"]-1], status=split["checked"])]
        part["rank"] = row["rank"]
        row["checked"] = split["checked"] if part["state"] != row["old"] else DAY
        row["locked"] = row["active"] and row["state"] != "窗口後補核"
        rows.append(row)
    signals(rows, today)
    dependencies(rows)
    return rows


def summary(rows):
    return dict(total=len(rows), routed=sum(r["state"] != "尚未分流" for r in rows),
                active=sum(r["active"] for r in rows),
                states=dict(collections.Counter(r["state"] for r in rows)))
