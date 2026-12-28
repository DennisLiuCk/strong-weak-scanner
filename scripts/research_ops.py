"""Read-only editorial triage, separate from investment scores and evidence dates."""
from collections import Counter
import datetime as dt
import json
import math
from urllib.parse import urlsplit
from pathlib import Path

import db_ro

ROOT = Path(__file__).resolve().parents[1]
PRIORITIES = ("來源衝突", "缺少可比資料", "優先核對", "例行核對", "已對齊期間")
FREQUENCY = {"基礎知識": 365, "產業結構": 180, "公司能力": 90, "商業曝險": 90,
             "客戶採用": 90, "事件待驗": None, "研究命題": None}


def quarter(day):
    d = dt.date.fromisoformat(day)
    if day[4:] not in ("-03-31", "-06-30", "-09-30", "-12-31"):
        raise ValueError("非季末：" + day)
    return f"{d.year}Q{d.month // 3}"


def changes(now, prior, conflict=False):
    if conflict:
        return {"reason": "原始文件尚未調節，不採用爭議數字。"}
    if any(not isinstance(r.get(k), (int, float)) or not math.isfinite(r[k])
           for r in (now, prior) for k in ("Revenue", "GrossProfit")):
        return {"reason": "兩季資料未齊，不補零。"}
    a, b = prior["Revenue"], now["Revenue"]
    if min(a, b) <= 0:
        return {"reason": "營收分母非正，暫不比較。"}
    growth = (b/a - 1)*100
    margin = (now["GrossProfit"]/b - prior["GrossProfit"]/a)*100
    return dict(revenueYoY=round(growth, 2), grossMarginPP=round(margin, 2),
                priority=abs(growth) >= 20 or abs(margin) >= 3)


def quarterly(con, articles):
    data = {}
    latest = con.execute("""SELECT max(date) FROM (
        SELECT f.date FROM financials f JOIN universe USING(stock_id)
        WHERE type='Revenue' GROUP BY f.date
        HAVING count(DISTINCT stock_id)=(SELECT count(*) FROM universe))""").fetchone()[0]
    if not latest:
        raise ValueError("無可用財報期間")
    prior = str(int(latest[:4])-1) + latest[4:]
    for sid, day, key, value in con.execute("""
        SELECT stock_id,date,type,value FROM financials JOIN universe USING(stock_id)
        WHERE date IN (?,?) AND type IN ('Revenue','GrossProfit')""", (latest, prior)):
        record = data.setdefault((sid, day), {})
        if key in record:
            raise ValueError("重複財報欄位：" + sid)
        record[key] = value
    period = quarter(latest)
    notes = {a["stockIds"][0]: a for a in articles if a["type"] == "formal_note"}
    result = []
    for sid, name in con.execute("SELECT stock_id,name FROM universe ORDER BY stock_id"):
        note = notes.get(sid, {})
        label = note.get("meta", {}).get("latestPeriod", "")
        blocked = note.get("statusTone") == "warning"
        diff = changes(data.get((sid, latest), {}), data.get((sid, prior), {}), blocked)
        aligned = label.replace(" ", "") == period
        level = 0 if blocked else 1 if "reason" in diff or not note else (
            4 if aligned else 2 if diff["priority"] else 3)
        result.append(dict(stock=sid, name=name, notePeriod=label, aligned=aligned, level=level,
                           action=PRIORITIES[level],
                           url=f"https://doc.twse.com.tw/server-java/t57sb01?step=1&colorchg=1&co_id={sid}"
                               f"&year={int(period[:4])-1911}&seamon={period[-1]}&mtype=A", **diff))
    return dict(period=period, prior=quarter(prior), companies=sorted(result, key=lambda r:r["level"]),
                counts=dict(Counter(r["action"] for r in result)),
                source="FinMind financials：單季 Revenue、GrossProfit；同公司去年同期比較。"
                       "毛利率＝毛利÷營收。營收變動達 ±20% 或毛利率差達 ±3 個百分點為人工初篩，"
                       "不是獨立核驗或評分。合併範圍、重編與一次性項目另查。")


def edge_kind(edge):
    if edge["evidenceState"] == "unverified":
        return "事件待驗"
    if edge["view"] == "company":
        if edge.get("financialAssessmentIds") or edge["commercialStage"] == "financial":
            return "商業曝險"
        if edge["commercialStage"] in ("qualification", "shipment", "deployment", "platform_listing"):
            return "客戶採用"
        return "公司能力"
    if edge["relation"] in ("contains", "includes", "measured_by"):
        return "基礎知識"
    return "產業結構"


def attach(lib, database):
    with db_ro.connect(database) as con:
        q = quarterly(con, lib["articles"])
    stocks = {r["stock"]: r for r in q["companies"]}
    policy = json.loads((ROOT/"config/research_lifecycle.json").read_text(encoding="utf8"))
    topics = []
    for article in lib["articles"]:
        key = article["id"]
        if key.startswith("formal-"):
            article["quarterly"] = stocks.get(key[7:])
        if not key.startswith("topic-"):
            continue
        task = policy.get(key[6:], ["待分流", "確認命題、證據與下次查核條件"])
        article["lifecycle"] = task
        topics.append(dict(id=key, action=task[0], next=task[1],
                           due=article["meta"]["reviewDue"], title=article["title"]))
    for graph in lib["knowledgeGraph"]["graphs"]:
        for edge in graph["edges"]:
            kind = edge_kind(edge)
            edge["reviewClass"] = kind
            span = FREQUENCY[kind]
            # Never use editorial cadence to extend the evidence deadline.
            limit = dt.date.fromisoformat(edge["asOf"]) + dt.timedelta(days=span) if span else None
            edge["triageDue"] = min(edge["reviewDue"], limit.isoformat()) if limit else edge["reviewDue"]
    lib["researchOps"] = dict(quarter=q, topics=topics, cadence=FREQUENCY, discovery=discover(q),
                              priorities=dict(Counter(t["action"] for t in topics)))


def discover(q):
    """New, testable leads, not a replacement for a frozen radar or an issuer claim."""
    leads = []
    for label, test, check in (
        ("營收成長、毛利率下滑", lambda y,m: y >= 20 and m <= -3, "比對產品組合和折舊；若只是匯率或認列時點，不推論價格壓力。"),
        ("收入收縮、毛利率回升", lambda y,m: y <= -10 and m >= 3, "毛利額是否也改善？若僅低毛利業務退出，不當作全面復甦。"),
        ("營收相近、毛利率變動", lambda y,m: abs(y) < 10 and abs(m) >= 5, "拆解良率、產品占比與一次性成本，對照去年同期附註。"),
    ):
        rows = [r for r in q["companies"] if "reason" not in r and test(r["revenueYoY"], r["grossMarginPP"])]
        if rows:
            leads.append(dict(label=label, check=check, stocks=[r["stock"] for r in rows]))
    return leads


def latest_rechecks(as_of):
    results = {}
    for path in sorted((ROOT/"notes/research_rechecks").glob("*.json")):
        seen = set()
        for r in json.loads(path.read_text(encoding="utf8")):
            key = r["id"]
            if (key in seen or not r["sources"] or r["rank"] < 1
                    or not all(r[k].strip() for k in ("action", "reason", "limit", "next"))
                    or dt.date.fromisoformat(r["checked"]).isoformat() != path.name[:10]):
                raise ValueError("複核紀錄不完整或重複：" + key)
            seen.add(key)
            for src in r["sources"]:
                link = urlsplit(src["url"])
                if link.scheme != "https" or not link.hostname or not all(
                        src[k].strip() for k in ("title", "locator", "date")):
                    raise ValueError("複核來源無法定位：" + key)
            if r["checked"] <= as_of:
                results[key] = r
    return results


def rechecks(lib):
    articles = {a["id"]: a for a in lib["articles"]}
    results = {k: r for k, r in latest_rechecks(lib["asOf"]).items()
               if k in articles and articles[k].get("date", "") <= r["checked"]}
    for key, r in results.items():
        articles[key]["recheck"] = r
    lib["researchOps"]["rechecks"] = sorted(results, key=lambda k: results[k]["rank"])


def editorial(lib, recent):
    rechecks(lib)
    archive = sorted((ROOT/"notes/research_changes").glob("*.json"))
    as_of = dt.date.fromisoformat(lib["asOf"])
    briefs = json.loads((ROOT/"config/research_briefs.json").read_text(encoding="utf8"))
    weekly = []
    for a in lib["articles"]:
        key, day = a["id"], a["date"]
        row = briefs.get(key)
        confidence = a.get("confidence") or {}
        if row and row[0] == day:
            _, category, question, change, next_step = row
        else:
            category = "內容複核"
            if key.startswith("topic-"):
                if day == a["meta"]["capturedAt"]:
                    category = "新議題"
                elif day == confidence.get("last_evidence_at"):
                    category = "主命題補證"
                else:
                    category = "文章修訂"
            elif a["meta"].get("eventKind"):
                category = "事件回顧"
            elif a.get("statusTone") == "warning":
                category = "來源衝突"
            question = a["readerTitle"]
            change = a["summary"]
            next_step = (a.get("readerBoundaryBrief") or {}).get("next") or a.get("readerQuestion") or ""
        entry = dict(id=key,date=day,kind=category,question=question,change=change,
                     next=next_step, evidence=confidence.get("last_evidence_at"), authored=bool(row and row[0]==day))
        a["dispatch"] = entry
        if 0 <= (as_of - dt.date.fromisoformat(day)).days < 7:
            weekly.append(entry)
    order = {key: i for i, key in enumerate(lib["researchOps"]["rechecks"])}
    weekly.sort(key=lambda x:(x["date"], x["authored"], -order.get(x["id"], len(order))), reverse=True)
    recent["week"] = weekly[:3]
    lib["researchOps"]["week"] = weekly
    snapshots = sorted((ROOT/"notes/research_outcomes").glob("????-??-??.json"))
    if snapshots:
        lib["researchOps"]["outcomes"] = json.loads(snapshots[-1].read_text(encoding="utf8"))
    if archive:
        diff = json.loads(archive[-1].read_text(encoding="utf8"))
        labels = {}
        for graph in lib["knowledgeGraph"]["graphs"]:
            nodes = {node["id"]: node["label"] for node in graph["nodes"]}
            for edge in graph["edges"]:
                key = edge["id"]
                if key in diff["changes"]:
                    edge["change"] = diff["changes"][key]
                    labels[key] = [graph["id"],edge["view"],nodes[edge["from"]]+" → "+nodes[edge["to"]]]
        lib["researchOps"]["history"] = dict(diff,labels=labels)



if __name__ == "__main__":
    html = (ROOT/"research.html").read_text(encoding="utf8")
    library, _ = json.JSONDecoder().raw_decode(html.split("const LIB=", 1)[1])
    attach(library, ROOT/"data/findmind.db")
    print(json.dumps(library["researchOps"], ensure_ascii=False, indent=2))
