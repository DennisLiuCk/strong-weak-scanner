"""Parallel research decisions. Never alter legacy evidence, monitoring or scores."""
import argparse
import csv
import datetime as dt
import json
import re
import subprocess
from pathlib import Path

import research_queue as rq
import research_links
import research_triage
import research_ops
import research_method_audit as audit

ROOT = Path(__file__).resolve().parents[1]
JOURNAL = ROOT / "notes/research_method_reviews/work_events.csv"


def signed(row, root=ROOT):
    # Only validate newly submitted closes against the live note. A later
    # edition must not invalidate (or retroactively complete) earlier work.
    stock = row["stock"]
    notes = list((root/"notes/qualitative").glob(stock + "_*.md"))
    if len(notes) != 1:
        return False
    meta = notes[0].read_text(encoding="utf8").split("-->", 1)[0]
    values = dict(re.findall(r"^(\w+):[ \t]*(.*)$", meta, re.M))
    return (values.get("verification_status") == "independently_verified"
            and values.get("review_method") == "offline_evidence_pack_independent_recalculation"
            and values.get("stock_id") == stock
            and values.get("evidence_pack_sha256") == row["receipt"]
            and values.get("latest_financial_period") == row["period"]
            and row["due"] <= values.get("reviewed_at", "") <= row["date"])


def obligations(rows, pairs, day, baseline=None):
    active, closed = {}, set()
    for n, row in enumerate(rows):
        key = row["topic_id"], row["monitor_id"], row["stock"], row["period"]
        date, due = [dt.date.fromisoformat(row[k]) for k in ("date", "due")]
        if not re.fullmatch(r"\d{4}", key[2]) or not re.fullmatch(r"\d{4} Q[1-4]", key[3]):
            raise ValueError("公司／期間格式錯誤")
        if date > day:
            raise ValueError("不可預填驗收")
        if row["action"] == "open" and key not in active and key not in closed and not row["receipt"]:
            active[key] = row
        elif (row["action"] == "close" and key in active
              and active[key]["due"] == row["due"] and active[key]["date"] <= row["date"]
              and re.fullmatch(r"[a-f0-9]{64}", row["receipt"])):
            if baseline is not None and n >= baseline and not signed(row):
                raise ValueError("未對上同公司、同季正式獨立複核：" + str(key))
            closed.add(key)
            del active[key]
        else:
            raise ValueError("工作重複、改期或缺驗收紀錄：" + str(key))
    if any(key[:2] not in pairs for key in active):
        raise ValueError("未完成工作不可隨監測項退役")
    return list(active.values())


def read_journal(pairs, day, ref=None):
    baseline = None
    if ref:
        name = JOURNAL.relative_to(ROOT).as_posix()
        if subprocess.check_output(["git", "ls-tree", ref, "--", name], cwd=ROOT):
            old = subprocess.check_output(["git", "show", ref + ":" + name], cwd=ROOT).decode().splitlines()
            if JOURNAL.read_text(encoding="utf8").splitlines()[:len(old)] != old:
                raise ValueError("內部工作只可追加")
            baseline = len(old) - 1
        else:
            baseline = 0
    with JOURNAL.open(encoding="utf8", newline="") as f:
        return obligations(csv.DictReader(f), pairs, day, baseline)


# A horizon is a reminder to inspect a particular fact, not proof that it is true.
CADENCE = {"基礎知識": 365, "產業結構": 180, "技術商業化": 60, "市場假說": 90,
           "公司財務": None, "政策法規": None}


def decision(t, policy, schedule, day):
    key, core = t["topic_id"], t["meta"]["thesis_claim_id"]
    kind = policy["kind"]
    if (kind not in CADENCE or core != policy["thesis"] or not policy["question"].strip()
            or not policy["known"].strip() or dt.date.fromisoformat(policy["edition"]) > day):
        raise ValueError("研究問題未對齊核心版本：" + key)
    active = [c for c in t["claims"] if c["status"] == "active"]
    sources = {s["source_id"]: s for s in t["sources"] if s["status"] == "active"}
    def most_recent(claims):
        return max((sources[s]["published_at"] or sources[s]["captured_at"])
                   for c in claims for s in c["supporting_source_ids"] + c["contrary_source_ids"]
                   if s in sources)
    thesis = next(c for c in active if c["claim_id"] == core)
    anchor = most_recent([thesis])
    newest = most_recent(active)
    monitors = [a for a in t["monitoring"] if a["status"] == "active"]
    direct = [a for a in monitors if core in a["claim_ids"]]
    first = any(a["next_check"] == t["review_due"] for a in direct)
    next_scan = min(schedule[key, a["monitor_id"]] for a in monitors)
    next_core = min((schedule[key, a["monitor_id"]] for a in direct), default=None)
    span = CADENCE[kind]
    due = (dt.date.fromisoformat(anchor) + dt.timedelta(days=span)).isoformat() if span else None
    if kind == "公司財務":
        state = "按原季留存，逐季重核"
    elif kind == "政策法規":
        state = "逐案查生效範圍"
    elif due < day.isoformat():
        state = "核心待重核"
    elif kind in ("基礎知識", "產業結構"):
        state = "框架可參考"
    else:
        state = "觀察期內"
    return dict(**policy, status=state, anchor=anchor, newest=newest, due=due,
                legacy=t["confidence"]["stale"], legacyDue=t["review_due"],
                evidence=t["confidence"]["effective_label"], verdict=thesis["label"],
                monitorCount=len(monitors), linked=len(direct), firstLinked=first,
                scan=next_scan, coreCheck=next_core, split=newest > anchor)


def decisions(topics, schedule, day):
    rules = json.loads((ROOT/"config/research_questions.json").read_text(encoding="utf8"))
    reviews = research_ops.latest_rechecks(day.isoformat())
    result = {}
    for t in topics:
        if t["status"] in {"resolved", "dismissed"}:
            continue
        key = t["topic_id"]
        row = decision(t, rules[key], schedule, day)
        record = reviews.get("topic-" + key, {})
        if record.get("core"):
            adjudicate(row, record, day)
        result[key] = row
    return result


def adjudicate(row, record, day):
    """A scoped editorial ruling is not a new source, nor a renewal of a claim."""
    c = record["core"]
    checked = record["checked"]
    if (c["claim"] != row["thesis"] or checked != row["edition"]
            or record["action"] not in {"縮限", "維持", "修正", "撤回"}
            or not c["why"].strip() or not c["ruling"].strip()
            or not c["priority"] > 0 or not record["sources"]
            or any(dt.date.fromisoformat(s["date"]).isoformat() > checked for s in record["sources"])
            or not checked < dt.date.fromisoformat(c["until"]).isoformat()):
        raise ValueError("核心複核缺少對應版本、日期或裁決：" + record["id"])
    row["priorStatus"] = row["status"]
    # Never move the frozen follow-up out when the parent is rescheduled.
    deadline = min(c["until"], row["coreCheck"] or c["until"])
    row["core"] = dict(c, until=deadline, checked=checked, action=record["action"])
    if (row["anchor"] == c["anchor"] and row["coreCheck"]
            and day.isoformat() < deadline and row["status"] == "核心待重核"):
        row["status"] = "已重核・" + record["action"] + "推論"


def claim_map(t, day, kind, monitors):
    """Index exact active claims; a newer sibling never becomes an edge citation."""
    src = {s["source_id"]: s for s in t["sources"] if s["status"] == "active"}
    result = {}
    for c in t["claims"]:
        if c["status"] != "active":
            continue
        cid = c["claim_id"]
        linked = [m for m in monitors if cid in m["claims"]]
        evidence = [s for s in c["supporting_source_ids"] + c["contrary_source_ids"] if s in src]
        anchor = max((src[s]["published_at"] or src[s]["captured_at"] for s in evidence), default=None)
        horizon = CADENCE[kind]
        due = ((dt.date.fromisoformat(anchor) + dt.timedelta(days=horizon)).isoformat()
               if anchor and horizon else None)
        result[cid] = dict(label=c["label"], anchor=anchor, due=due,
            basis=evidence, contrary=[s for s in c["contrary_source_ids"] if s in src],
            watch=[m["monitor"] for m in linked], pending=not anchor or bool(due and due < day.isoformat()))
    return result


def attach_questions(lib):
    desk = lib["reviewDesk"]
    for a in lib["articles"]:
        key = a["id"].removeprefix("topic-")
        if key not in desk["topics"]:
            continue
        row = desk["topics"][key]
        checked = a.get("recheck", {}).get("checked")
        if not checked or checked != row["edition"] or a["date"] > checked:
            raise ValueError("四問與複核版本不符：" + key)
        for name in ("question", "known", "change", "unknown", "watch"):
            if not row[name].strip() or len(row[name]) > 95:
                raise ValueError("四問需提供短句：" + key + name)
        a["dispatch"].update(question=row["question"], change=row["change"], next=row["watch"])
    for graph in lib["knowledgeGraph"]["graphs"]:
        for edge in graph["edges"]:
            for ref in edge["claimRefs"]:
                key, cid = ref["ref"].split("#")
                if key in desk["topics"] and cid not in desk["topics"][key]["claims"]:
                    raise ValueError("圖譜與主張索引不一致：" + ref["ref"])


def evaluate(topics, reviews, day, ref=None):
    schedule = audit.effective_monitor_schedule(topics, reviews)
    tasks = read_journal(schedule, day, ref)
    work = dict(schedule)
    for task in tasks:
        key = task["topic_id"], task["monitor_id"]
        work[key] = min(work[key], task["due"])
    today = day.isoformat()
    checks = research_links.assess(topics, reviews, schedule, work, day, ref, tasks)
    checks["routing"] = research_triage.evaluate(topics, checks, today)
    checks["triage"] = research_triage.summary(checks["routing"])
    questions = decisions(topics, schedule, day)
    for t in topics:
        key = t["topic_id"]
        if key in questions:
            row = questions[key]
            row["claims"] = claim_map(t, day, row["kind"], checks["rows"][key])
    return dict(asOf=today, monitors=len(schedule), originalDue=sum(v <= today for v in schedule.values()),
                checks=checks,
                workDue=sum(v <= today for v in work.values()), tasks=tasks,
                topics=questions,
                stale=sum(t["confidence"]["stale"] for t in topics))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline-ref")
    parser.add_argument("--actions", action="store_true", help="僅列本班需處理的分項，不取代母項")
    parser.add_argument("--full", action="store_true", help="含每題追蹤與來源健康")
    args = parser.parse_args()
    day = rq.taipei_today()
    topics = rq.load_topics(as_of=day)
    report = evaluate(topics, audit.load_monitor_reviews(topics, day), day, args.baseline_ref)
    if args.actions:
        report = [r for r in report["checks"]["routing"] if r["active"]]
    elif not args.full:
        checks = report.pop("checks")
        report["questions"] = len(report.pop("topics"))
        report.update(links=len(checks["sites"]), reachable=checks["reachable"], gaps=checks["outcomes"],
                      parts=checks["parts"], triage=checks["triage"])
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
