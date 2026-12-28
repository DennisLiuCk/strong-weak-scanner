import datetime as dt
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import research_guard as guard


class GuardTest(unittest.TestCase):
    def test_holiday_and_uncovered(self):
        cal = guard.market_calendar.load()
        self.assertEqual(guard.previous_day(dt.date(2026, 12, 28), cal), "2026-12-24")
        with self.assertRaises(ValueError):
            guard.previous_day(dt.date(2100, 1, 5), cal)

    def test_does_not_certify_an_older_healthy_day_or_unknown_deployment(self):
        day = "2026-12-24"
        checks = {k: dict(status="complete") for k in ("pages","publication","ranking","raw")}
        health = dict(data_date=day, checks=checks)
        checks["publication"].update(latest_score_date=day, oos_eligible=True)
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            archive = root / 'archive'
            archive.mkdir()
            (archive / 'manifest.json').write_text('["2026-12-24"]')
            (archive / (day + '.html')).touch()
            guard.verify(day, health, root)
            with self.assertRaises(RuntimeError):
                guard.verify("2026-12-28", health, root)
            for key in checks:
                checks[key]['status'] = 'unknown'
                with self.assertRaises(RuntimeError):
                    guard.verify(day, health, root)
                checks[key]['status'] = 'complete'

    def test_padded_title_preserves_raw_identity(self):
        sample = {"公司代號":"3037", "發言日期":"1151227", "出表日期":"1151228", "主旨 ":"復工"}
        row = guard.batch("twse", [sample], {"3037"})
        self.assertEqual(row["items"][0]["sha256"], guard.scan.canonical_row_sha256(sample))
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            guard.save(row, folder)
            row["items"][0]["subject"] = ""
            guard.save(row, folder)
            d = dt.date(2026, 12, 27)
            self.assertEqual([x["subject"] for x in guard.coverage(d,d,folder)["items"]], ["復工"])

    def test_split_batches_partial_missing_tamper(self):
        sample = dict(公司代號="2330", 發言日期="1151226", 出表日期="1151227", 主旨="公告")
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            d = dt.date(2026, 12, 26)
            with self.assertRaises(ValueError):
                guard.batch("twse", [], {"2330"})
            row = guard.batch("twse", [sample], {"2330"})
            p = guard.save(row, folder)
            self.assertEqual(p, guard.save(row, folder))
            newer = {**sample, "發言日期":"1151227","出表日期":"1151228"}
            with self.assertRaises(ValueError):
                guard.batch("twse", [sample,newer], {"2330"})
            guard.save(guard.batch("tpex", [newer], {"2330"}), folder)
            window = guard.coverage(d, d + dt.timedelta(days=1), folder)
            self.assertEqual(len(window['items']), 2)
            self.assertEqual(window['missing'], {"twse":["2026-12-27"],"tpex":["2026-12-26"]})
            p.write_bytes(b'{}')
            with self.assertRaises(ValueError):
                guard.coverage(d, d, folder)
