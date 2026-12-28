import datetime as dt
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import research_outcomes as ro


class OutcomesTest(unittest.TestCase):
    def test_no_early_or_duplicate_credit_and_backlog_survives_a_weekend(self):
        clock = dt.datetime(2026,12,28,21,59,tzinfo=ro.TZ)
        receipt = 'notes/research_method_reviews/2026-12-28_conflicts.md'
        with tempfile.TemporaryDirectory() as tmp:
            folder=Path(tmp)
            self.assertEqual(ro.due(clock,folder),[])
            with self.assertRaises(ValueError):
                ro.complete('2026-12-28',receipt,'early',clock,folder)
            later=clock+dt.timedelta(days=6)
            self.assertEqual([r['slot'] for r in ro.due(later,folder)],
                             ['2026-12-28','2026-12-30','2027-01-01'])
            for slot,source in [('2026-12-30',receipt),('2026-12-28','notes/../README.md')]:
                with self.assertRaises(ValueError):
                    ro.complete(slot,source,'invalid',later,folder)
            ro.complete('2026-12-28',receipt,'tested',later,folder)
            self.assertEqual(ro.due(later,folder)[0]['slot'],'2026-12-30')
            with self.assertRaises(ValueError):
                ro.complete('2026-12-28',receipt,'duplicate',later,folder)

            with self.assertRaises(ValueError):
                ro.complete('2026-12-30',receipt,'reuse',later,folder)

    def test_counts_are_not_a_hit_rate(self):
        r=dict(result="not_yet_testable",topic_id="a",monitor_id="T1",claim_action="none")
        out=ro.review_counts([r,r,dict(r,topic_id="b"),dict(r,result="new_contrary")])
        self.assertEqual((out["events"],out["unique"],out["repeatedPending"]),(4,2,1))
        self.assertNotIn("rate",out)

    def test_baseline_readers_are_unknown(self):
        path=ro.ROOT/'notes/research_outcomes/2026-12-28.json'
        summary=json.loads(path.read_text(encoding='utf8'))
        self.assertIsNone(summary['audience'])
        self.assertEqual(summary['reviews']['events'],sum(summary['reviews']['results'].values()))
        self.assertEqual(summary['reviews']['unique'],171)
        self.assertEqual(summary['companies'],121)
