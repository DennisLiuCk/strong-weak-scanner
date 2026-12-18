"""Actions 晚場與凌晨重試共用的資料日期；只讀正式發布紀錄。"""
import datetime as dt
import os
from contextlib import closing

import db_ro
import fetch_daily as fd


def plan(con, now, scheduled, requested="complete"):
    utc = now.astimezone(dt.timezone.utc)
    target = utc.date()
    if scheduled and utc.hour < 10:
        # 最早的 cron 是 UTC 10:07；若跨過 UTC 午夜才輪到，是前一晚的工作。
        target -= dt.timedelta(days=1)
    day = target.isoformat()
    if not scheduled:
        return requested, day  # 手動 complete 仍由 fetch_daily 的 23:40 硬門檻把關
    if con.execute("SELECT 1 FROM oos_snapshot_runs WHERE is_official=1 AND data_date=?",
                   (day,)).fetchone():
        return "skip", day
    return ("complete" if fd.final_pass_ready(day, now) else "early"), day


if __name__ == "__main__":
    with closing(db_ro.connect(fd.DB)) as db:
        mode, day = plan(db, fd.taipei_now(), os.environ["EVENT_NAME"] == "schedule",
                         os.environ.get("REQUESTED_MODE") or "complete")
    print(f"本次模式: {mode}，資料目標日: {day}")
    with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as output:
        print(f"mode={mode}", f"target_date={day}", sep="\n", file=output)
