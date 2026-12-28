"""Monthly editorial outcomes, and missed research shifts in Taiwan local time."""
import argparse
import csv
import datetime as dt
import json
import subprocess
from collections import Counter
from pathlib import Path

from research_guard import TZ, coverage

ROOT = Path(__file__).resolve().parents[1]
SHIFTS = ROOT / "notes/research_shifts"
START = dt.date(2026, 12, 28)
ROLES = {0: "一手取件與探索", 2: "公司深研與反證", 4: "四問整合與週報"}


def due(now, folder=SHIFTS):
    if now.tzinfo is None:
        raise ValueError("需帶時區")
    now = now.astimezone(TZ)
    output = []
    receipts = set()
    for i in range((now.date()-START).days+1):
        day = START + dt.timedelta(days=i)
        if day.weekday() not in ROLES or (day == now.date() and now.hour < 22):
            continue
        key = day.isoformat()
        path = folder / (key + ".json")
        if not path.exists():
            output.append({"slot":key, "role":ROLES[day.weekday()]})
            continue
        row = json.loads(path.read_text(encoding="utf8"))
        evidence = Path(row["receipt"])
        completed = dt.datetime.fromisoformat(row["completed"])
        if (row["slot"] != key or row["role"] != ROLES[day.weekday()] or
                completed.tzinfo is None or completed < dt.datetime.combine(day,dt.time(22),TZ)
                or completed > now or (ROOT/evidence).resolve() in receipts or not row["outcome"].strip() or not valid_receipt(evidence)):
            raise ValueError("班次紀錄有誤：" + key)
        receipts.add((ROOT/evidence).resolve())
    return output


def valid_receipt(path):
    return (not path.is_absolute() and path.parts[:1] == ("notes",)
            and (ROOT/path).resolve().is_relative_to(ROOT/"notes")
            and (ROOT/path).is_file() and path.suffix in (".md",".json")
            and "research_shifts" not in path.parts and (ROOT/path).stat().st_size > 0)


def complete(slot, receipt, outcome, now, folder=SHIFTS):
    queue = due(now, folder)
    if not queue or slot != queue[0]["slot"] or not valid_receipt(Path(receipt)) or not outcome.strip():
        raise ValueError("必須按序、以實際研究紀錄結案；不得提前或重複")
    for path in folder.glob("*.json"):
        previous = json.loads(path.read_text(encoding="utf8"))
        if (ROOT/previous["receipt"]).resolve() == (ROOT/receipt).resolve():
            raise ValueError("不得重複使用其他班次的交付紀錄")
    folder.mkdir(parents=True, exist_ok=True)
    with (folder / (slot+".json")).open("x",encoding="utf8",newline="\n") as out:
        json.dump(dict(queue[0], receipt=receipt, outcome=outcome,
                       completed=now.astimezone(TZ).isoformat(timespec="seconds")),out,ensure_ascii=False,indent=2)
        out.write("\n")


def review_counts(rows):
    pending = Counter((r["topic_id"], r["monitor_id"]) for r in rows
                      if r["result"] in ("no_new_evidence","not_yet_testable"))
    return dict(events=len(rows), unique=len({(r["topic_id"],r["monitor_id"]) for r in rows}),
                results=dict(Counter(r["result"] for r in rows)),
                repeatedPending=sum(n-1 for n in pending.values()),
                actions=dict(Counter(r["claim_action"] for r in rows)))


def capture_lags(items):
    # First *published index*, not the time the issuer filed or a reader reacted.
    if not items:
        return []
    history=subprocess.check_output(
        ["git","log","--diff-filter=A","--format=%cI","--name-only","--","data/research_announcements/"],
        cwd=ROOT, encoding="utf8")
    dates={}
    for line in history.splitlines():
        if line.startswith("data/research_announcements/"):
            dates[Path(line).name]=stamp
        elif line.strip():
            stamp=dt.datetime.fromisoformat(line).astimezone(TZ).date()
    return [(dates[r["file"]]-dt.date.fromisoformat(r["date"])).days
            for r in items if r["file"] in dates]


def monthly(lib):
    day = dt.date.fromisoformat(lib["asOf"])
    first = day.replace(day=1)
    def within(date):
        return first.isoformat() <= date[:10] <= day.isoformat()
    def rows(path, key):
        with (ROOT/path).open(encoding="utf-8-sig",newline="") as stream:
            return [r for r in csv.DictReader(stream) if within(r[key])]
    reviews = rows("notes/research_method_reviews/monitor_reviews.csv","checked_at")
    scans = rows("notes/research_topics/scan_log.csv","scanned_at")
    ops = lib["researchOps"]
    articles = [a for a in lib["articles"] if a["id"].startswith("topic-")]
    companies = ops["quarter"]["companies"]
    graph = ops.get("history", {})
    window = coverage(first,day)
    lag=capture_lags(window["items"])
    desk = lib.get("reviewDesk", {})
    checks = desk.get("checks", {})
    targets = [a for group in checks.get("rows", {}).values() for a in group]
    progress = dict(reachable=checks.get("reachable"), registered=len(checks.get("sites", {})),
                    reviewedMonitors=len(targets), oldDue=desk.get("originalDue"), workDue=desk.get("workDue"),
                    internal=len(desk.get("tasks", [])), gaps=checks.get("outcomes", {}),
                    revisit=sum(a["reassess"] for a in targets), manual=sum(a["waiting"] >= 8 for a in targets),
                    directGaps=sum(not a["linked"] for a in desk.get("topics", {}).values()))
    return dict(captureSample=len(lag),maxCalendarLag=max(lag,default=None),asOf=day.isoformat(), since=first.isoformat(), reviews=review_counts(reviews),
                decisionProgress=progress,
                scans=dict(Counter(r["scope"] for r in scans)), period=ops["quarter"]["period"],
                companies=len(companies), aligned=sum(r["aligned"] for r in companies),
                comparableAligned=sum(r["aligned"] and r["level"]==4 for r in companies),
                conflicts=sum(r["level"]==0 for r in companies),
                newTopics=sum(within(a["meta"]["capturedAt"]) for a in articles),
                updated=sum(within(a["date"]) for a in articles),
                thesisEvidence=sum(within(a["confidence"].get("last_evidence_at") or "") for a in articles),
                stale=sum(bool(a["confidence"].get("stale")) for a in articles),
                delays={m:len(ds) for m,ds in window["missing"].items()},
                observedRows=len(window["items"]),
                graphSince=graph.get("since"),graphUntil=graph.get("until"),
                graphChanges=dict(Counter(graph.get("changes",{}).values())),
                audience=None)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--baseline-ref")
    operation=p.add_mutually_exclusive_group()
    operation.add_argument("--complete", metavar="YYYY-MM-DD")
    p.add_argument("--receipt", default="")
    p.add_argument("--outcome", default="")
    operation.add_argument("--snapshot",action="store_true")
    operation.add_argument("--watch", action="store_true")
    opts = p.parse_args()
    clock = dt.datetime.now(TZ)
    if opts.watch:
        pending = due(clock)
        print(json.dumps({"pending": pending},ensure_ascii=False,indent=2))
        if pending and pending[0]["slot"] < clock.date().isoformat():
            raise SystemExit("研究班次尚未交付，請按序補跑：" + pending[0]["slot"])
        raise SystemExit(0)
    if opts.baseline_ref:
        modified = subprocess.check_output([
            "git", "diff", "--name-only", "--no-renames", "--diff-filter=MDT",
            opts.baseline_ref, "--", "notes/research_changes/", "notes/research_outcomes/",
            "notes/research_shifts/", "notes/research_rechecks/", "notes/research_parts/",
            "notes/research_triage/", "data/research_announcements/"], cwd=ROOT, encoding="utf8")
        if modified:
            raise ValueError("不可覆寫或移除歷史紀錄：" + modified)
    html = (ROOT/"research.html").read_text(encoding="utf8")
    lib,_ = json.JSONDecoder().raw_decode(html.split("const LIB=",1)[1])
    report=monthly(lib)
    if opts.complete:
        complete(opts.complete,opts.receipt,opts.outcome,clock)
    pending = due(clock)
    if opts.snapshot:
        if report["asOf"] != clock.date().isoformat():
            raise ValueError("請先重建今日網站")
        folder=ROOT/"notes/research_outcomes"
        folder.mkdir(exist_ok=True)
        path=folder/(report["asOf"]+".json")
        with path.open("x",encoding="utf8",newline="\n") as out:
            json.dump(report,out,ensure_ascii=False,indent=2)
            out.write("\n")
    print(json.dumps({"pending":pending,"publication":report},ensure_ascii=False,indent=2))
