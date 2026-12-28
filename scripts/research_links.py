"""Source accessibility logs, separate from market evidence. No network at build."""
from collections import Counter, defaultdict
import csv
import datetime as dt
import hashlib
import json
from urllib.parse import urlsplit
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
LINKS = ROOT/"notes/research_link_checks"
ROUTES = {
    "財務拆分": "查同季申報附註與法說調節；缺產品分母，停在部門口徑",
    "出貨對象": "對照原廠交貨與買方收貨紀錄；同型號、時間及數量才能合併",
    "合約範圍": "查合約附件與履約方公告；分開預約、付款和交付",
    "同條件實測": "查官方測試報告和版本庫；對齊同一配置、負載及量測條件",
    "現場投運": "查營運方服務目錄與場址啟用紀錄；分開測試和正式營運",
    "產品驗收": "查平台認證表和買方驗收原件；產品頁不代替同版本放行",
    "版本標準": "查標準組織正式版與勘誤；草案或會員目錄不等於合規",
    "更正調節": "查原發布者更正版與交易所異動欄，重算兩版差額",
    "獨立簽核": "查同季完整季報、證據包與獨立簽核；新版不得補舊版",
    "適用條款": "查主管機關公報與附件，核實適用對象、生效及豁免",
}
GAPS = {"首次查核", "新增支持", "新增反證", "範圍內無新增", "來源受阻", "內部待驗",
        "等待事件", "拆開條件", "分項追蹤", "缺可比欄位"}


def split_history(day, reviews, directory=None):
    """Latest child observations; a pass can never propagate to siblings or parent."""
    directory = directory or ROOT / "notes/research_parts"
    latest = {}
    receipts = {(r["topic_id"], r["monitor_id"], r["review_id"]): r["checked_at"]
                for r in reviews}
    for path in sorted(directory.glob("*.json")):
        stamp = dt.date.fromisoformat(path.name[:10]).isoformat()
        if stamp > day.isoformat():
            continue
        seen = set()
        for entry in json.loads(path.read_text(encoding="utf8")):
            pair = entry["topic"], entry["monitor"]
            parts = entry["parts"]
            if (pair in seen or receipts.get((*pair, entry["review"]), "9999") > stamp
                    or not entry["reason"].strip() or not entry["sources"] or entry["priority"] < 1
                    or len(parts) < 2 or len({p["test"].strip() for p in parts}) != len(parts)
                    or any(not s["locator"].strip() or not urlsplit(s["url"]).hostname
                           or urlsplit(s["url"]).scheme != "https" for s in entry["sources"])):
                raise ValueError("分項缺對應原查核或一手來源：" + str(pair))
            seen.add(pair)
            previous = latest.get(pair, {}).get("parts", [])
            for n, p in enumerate(parts, 1):
                if p["state"] in {"有依據", "遭反證"} and not 1 <= p.get("source", 0) <= len(entry["sources"]):
                    raise ValueError("分項判斷缺直接來源：" + str(pair))
                if (p["id"] != f"{pair[1]}.{n}" or not p["test"].strip()
                        or p["state"] not in {"有依據", "待驗證", "遭反證", "已撤回"}):
                    raise ValueError("分項編號或判定無效：" + str(pair))
            if [p["test"] for p in previous] != [p["test"] for p in parts[:len(previous)]]:
                raise ValueError("不得重用或移除分項，請另列撤回：" + str(pair))
            latest[pair] = dict(entry, checked=stamp)
    return latest


def attach_parts(rows, history, day):
    count = Counter()
    for key, group in rows.items():
        for item in group:
            pair = key, item["monitor"]
            entry = history.get(pair)
            if not entry:
                if item["gap"] == "分項追蹤":
                    raise ValueError("缺分項裁決：" + str(pair))
                continue
            # Even if the parent moves forward, retain the last dated results as history.
            stale = entry["review"] != item["review"] or item["due"] <= day.isoformat()
            item["split"] = dict(entry, stale=stale)
            count.update("待重核" if stale else p["state"] for p in entry["parts"])
    return dict(count)


def watchpoints(topics):
    for topic in topics:
        if topic["status"] in ("resolved", "dismissed"):
            continue
        sources = {s["source_id"]: s for s in topic["sources"]}
        for monitor in topic["monitoring"]:
            if monitor["status"] == "active":
                yield (topic["topic_id"], monitor["monitor_id"]), monitor, [
                    sources[i] for i in monitor["watch_source_ids"]]


def digest(url):
    return hashlib.sha256(url.encode()).hexdigest()


def inventory(day, ref):
    if ref:
        names = subprocess.check_output(["git", "ls-tree", "-r", "--name-only", ref, "--",
            "notes/research_link_checks/"], cwd=ROOT).decode().splitlines()
        for name in names:
            old = subprocess.check_output(["git", "show", ref + ":" + name], cwd=ROOT)
            if (ROOT/name).read_bytes().splitlines() != old.splitlines():
                raise ValueError("禁止修改歷史連線紀錄：" + name)
    lookup = defaultdict(list)
    for path in sorted(LINKS.glob("*.csv")):
        stamp = dt.date.fromisoformat(path.stem)
        if stamp > day:
            raise ValueError("不可使用未來的來源檢查")
        seen = set()
        with path.open(encoding="utf8", newline="") as f:
            for r in csv.DictReader(f):
                k, state = r["url_sha256"], r["result"]
                if (k in seen or not re.fullmatch("[0-9a-f]{64}", k) or not state
                        or not 0 <= int(r["bytes_read"]) <= 32768
                        or (int(r["bytes_read"]) and not re.fullmatch("[0-9a-f]{64}", r["prefix_sha256"]))):
                    raise ValueError("重複或不完整的連線紀錄：" + k)
                seen.add(k)
                lookup[k].append((path.stem, state, int(r["bytes_read"]) > 0))
    return lookup


def health(history):
    good = [d for d, s, body in history if s == "200" and body]
    bad = [d for d, s, body in history if s != "200" or not body]
    return dict(result=history[-1][1] if history else "未查",
                ok=good[-1] if good else None, failed=bad[-1] if bad else None,
                accessible=bool(good and (not bad or good[-1] > bad[-1])))


def route(n, gap, access):
    if gap == "內部待驗":
        return "交付獨立核對"
    if n >= 8:
        return "人工裁決：轉事件等待或提請退役"
    if n >= 5:
        return "重審公開可得性與驗收門檻"
    if n >= 3 or gap == "來源受阻" or not access:
        return "切換官方查核路徑"
    return "等待觸發" if gap == "等待事件" else "依期核對"


def assess(topics, reviews, schedule, work, day, ref, tasks):
    from research_method_audit import monitor_review_progress
    with (ROOT/"config/research_checks.csv").open(encoding="utf8", newline="") as f:
        rules = list(csv.DictReader(f))
    entries = {(r["topic_id"], r["monitor_id"]): r for r in rules}
    if len(entries) != len(rules):
        raise ValueError("追蹤條件重複")
    streak = {(r["topicId"], r["monitorId"]): r["consecutiveCheckDates"]
              for r in monitor_review_progress(topics, reviews, day)["notYetTestableRuns"]}
    last = {(r["topic_id"], r["monitor_id"]): r for r in reviews if r["checked_at"] <= day.isoformat()}
    history = inventory(day, ref)
    sites, rows = {}, defaultdict(list)
    if set(schedule) != set(entries):
        raise ValueError("追蹤分流與啟用項目不符：" + str(set(schedule) ^ set(entries)))
    for pair, item, refs in watchpoints(topics):
        rule = entries[pair]
        r = last.get(pair, {})
        gap = rule["gap"]
        if (gap not in GAPS or rule["check"] not in ROUTES
                or rule["review_id"] != r.get("review_id", "")):
            raise ValueError("請同步重審追蹤缺口及最新 review_id：" + str(pair))
        pending = any((x["topic_id"], x["monitor_id"]) == pair for x in tasks)
        if (gap == "內部待驗") != pending:
            raise ValueError("內部待驗須與獨立工作帳本相符：" + str(pair))
        ids = []
        for s in refs:
            k = digest(s["url"])
            ids.append(k)
            sites[k] = dict(url=s["url"], **health(history[k]))
        n = streak.get(pair, 0)
        readable = sum(sites[k]["accessible"] for k in ids)
        rows[pair[0]].append(dict(monitor=pair[1], metric=item["metric"], claims=item["claim_ids"],
            trigger=item["trigger"], invalidation=item["invalidation"], links=ids, frequency=item["frequency"],
            before=schedule[pair], due=work[pair], gap=gap, check=rule["check"], alternative=ROUTES[rule["check"]],
            review=r.get("review_id"), checked=r.get("checked_at"), waiting=n,
            action=route(n, gap, bool(readable)), repair=readable < len(ids) or gap == "來源受阻",
            alternate=n >= 3 or not readable or gap == "來源受阻", reassess=n >= 5))
    parts = attach_parts(rows, split_history(day, reviews), day)
    return dict(rows=dict(rows), parts=parts, sites=sites, reachable=sum(s["accessible"] for s in sites.values()),
                outcomes=dict(Counter(r["gap"] for r in rules)))


def probe(url):
    """Never send credentials, chase redirects or treat accessibility as evidence."""
    from urllib import request, error

    class NoRedirect(request.HTTPRedirectHandler):
        def redirect_request(self, *args):
            return None

    try:
        req = request.Request(url, headers={"User-Agent": "ResearchLinkCheck/1.0"})
        with request.build_opener(NoRedirect()).open(req, timeout=8) as response:
            body = response.read(32768)
            return response.status, len(body), hashlib.sha256(body).hexdigest()
    except error.HTTPError as exc:
        exc.close()
        return exc.code, 0, ""
    except (OSError, ValueError) as exc:
        return type(exc).__name__, 0, ""


def check_links():
    import time
    from concurrent.futures import ThreadPoolExecutor
    from urllib.parse import urlsplit
    import research_queue as rq
    day = rq.taipei_today()
    path = LINKS/(day.isoformat() + ".csv")
    if path.exists():
        raise ValueError("已有當日檢查，不覆寫")
    approved = inventory(day, None)
    hosts = defaultdict(set)
    for _, _, refs in watchpoints(rq.load_topics(as_of=day)):
        for s in refs:
            url = s["url"]
            parts = urlsplit(url)
            if (digest(url) not in approved or parts.scheme != "https" or parts.username
                    or not parts.hostname or parts.port or "token=" in parts.query.lower()):
                print("新網址須先人工查核：" + digest(url))
                continue
            hosts[parts.hostname].add(url)

    def group(urls):
        rows = []
        for n, url in enumerate(sorted(urls)):
            if n:
                time.sleep(.6)
            rows.append((digest(url), *probe(url)))
        return rows

    with ThreadPoolExecutor(8) as pool:
        rows = sorted(r for batch in pool.map(group, hosts.values()) for r in batch)
    if not rows:
        raise ValueError("沒有可檢查的網址")
    with path.open("x", encoding="utf8", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(("url_sha256","result","bytes_read","prefix_sha256"))
        writer.writerows(rows)
    print(path, len(rows))


if __name__ == "__main__":
    import argparse
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--probe", required=True, action="store_true")
    cli.parse_args()
    check_links()
