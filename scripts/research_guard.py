"""Independent daily guard; append one immutable public filing index per distinct batch."""
import argparse
import datetime as dt
import hashlib
import json
from pathlib import Path

import market_calendar
import operational_health
import research_event_scan as scan

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / "data" / "research_announcements"
TZ = dt.timezone(dt.timedelta(hours=8))
MARKETS = ("twse", "tpex")


def previous_day(today, calendar):
    for offset in range(1, 32):
        day = (today - dt.timedelta(days=offset)).isoformat()
        state = calendar.status(day)["state"]
        if state == "trading":
            return day
        if state != "closed":
            raise ValueError("缺少交易日曆：" + day)
    raise ValueError("無法確認前一交易日")


def verify(expected, health, root=ROOT):
    checks = health["checks"]
    failures = [k for k in ("raw", "publication", "ranking", "pages")
                if checks[k]["status"] != "complete"]
    if health["data_date"] != expected or checks["publication"]["latest_score_date"] != expected:
        failures.append("資料日不符")
    if not checks["publication"]["oos_eligible"]:
        failures.append("快照逾時")
    archive = root / "archive"
    if (not (archive / (expected + ".html")).is_file()
            or expected not in json.loads((archive / "manifest.json").read_text(encoding="utf8"))):
        failures.append("歷史頁缺漏")
    if failures:
        raise RuntimeError(f"{expected} 未通過發布監督：" + "、".join(failures))


def batch(market, rows, ids):
    if not rows or len({scan._output_date(r) for r in rows}) != 1:
        raise ValueError("官方批次空白或混日")
    stamp = scan._output_date(rows[0])
    items, days, hashes = [], set(), []
    for r in rows:
        sid, day = scan._stock_id(r), scan._speech_date(r)
        if not sid or day > stamp:
            raise ValueError("公告日期或代號異常")
        fingerprint = scan.canonical_row_sha256(r)
        hashes.append(fingerprint)
        days.add(day.isoformat())
        if sid in ids:
            # TWSE uses "主旨 " in some batches. Keep the raw row hash untouched.
            title = next((str(v).strip() for k, v in r.items()
                          if k.strip() in ("主旨", "Subject") and v and str(v).strip()), "")
            items.append(dict(stock=sid, date=day.isoformat(), sha256=fingerprint,
                              subject=title[:200]))
    return dict(market=market, source=scan.ENDPOINTS[market + "_announcements"],
                output=stamp.isoformat(), observed=sorted(days), rows=len(rows),
                universe=sorted(ids), items=sorted(items, key=lambda x: x["sha256"]),
                batch_sha256=hashlib.sha256("".join(sorted(hashes)).encode()).hexdigest())


def save(record, folder=ARCHIVE):
    raw = (json.dumps(record, ensure_ascii=False, sort_keys=True) + "\n").encode()
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / ('{output}-{market}-'.format(**record) + hashlib.sha256(raw).hexdigest() + '.json')
    if not path.exists():
        with path.open('xb') as out:
            out.write(raw)
    elif path.read_bytes() != raw:
        raise ValueError("既有索引內容異常")
    return path


def coverage(start, end, folder=ARCHIVE):
    if end < start:
        raise ValueError("日期範圍錯誤")
    days = {(start + dt.timedelta(days=i)).isoformat() for i in range((end-start).days + 1)}
    gaps, items = {m: set(days) for m in MARKETS}, {}
    for path in sorted(folder.glob("*.json")):
        raw = path.read_bytes()
        if not path.stem.endswith("-" + hashlib.sha256(raw).hexdigest()):
            raise ValueError(f"公告索引驗證失敗：{path.name}")
        record = json.loads(raw)
        market = record["market"]
        for day in record["observed"]:
            if day < record["output"]:
                gaps[market].discard(day)
        for item in record["items"]:
            if item["date"] in days:
                key = (market, item["sha256"])
                if key not in items or (not items[key].get("subject") and item.get("subject")):
                    items[key] = dict(item, market=market, file=path.name)
    return {"missing": {k: sorted(v) for k,v in gaps.items()}, "items": list(items.values())}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["guard", "capture", "window"])
    parser.add_argument("--start", type=dt.date.fromisoformat)
    parser.add_argument("--end", type=dt.date.fromisoformat)
    opts = parser.parse_args()
    today = dt.datetime.now(TZ).date()
    if opts.action == "guard":
        day = previous_day(today, market_calendar.load())
        health = operational_health.build_health(check_pages=True)
        print(operational_health.render(health))
        verify(day, health)
    elif opts.action == "window":
        print(json.dumps(coverage(opts.start or today-dt.timedelta(days=7),
                                  opts.end or today-dt.timedelta(days=1)), ensure_ascii=False))
    else:
        errors = []
        for market in MARKETS:
            try:
                rows = scan.fetch_json(scan.ENDPOINTS[market + "_announcements"])
                record = batch(market, rows, scan.load_universe())
                print(save(record), record["observed"], len(record["items"]))
                if not today-dt.timedelta(days=1) <= dt.date.fromisoformat(record["output"]) <= today:
                    errors.append(market + " 出表日異常")
            except (ValueError, OSError, RuntimeError, scan.ResearchEventScanError) as exc:
                errors.append(f"{market}: {exc}")
        if errors:
            raise SystemExit("；".join(errors))


if __name__ == "__main__":
    main()
