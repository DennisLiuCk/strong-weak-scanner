import datetime as dt
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/"scripts"))
import research_review as rr
import research_links as links


class VerificationTest(unittest.TestCase):
    def test_no_response_is_not_negative_evidence(self):
        item = links.health([("2026-12-01","200",True), ("2026-12-21","302",False)])
        self.assertEqual((item["ok"],item["failed"]), ("2026-12-01","2026-12-21"))
        self.assertFalse(item["accessible"])
        self.assertFalse(links.health([("2026-12-01","200",False)])["accessible"])
        self.assertFalse(links.health([])["accessible"])

    def test_waiting_escalation_and_priority(self):
        for n, prefix in [(2,"依期"),(3,"切換"),(5,"重審"),(8,"人工")]:
            self.assertTrue(links.route(n,"缺可比欄位",True).startswith(prefix))
        self.assertEqual(links.route(21,"內部待驗",False),"交付獨立核對")

    def test_secondary_publication_never_refreshes_primary(self):
        t = dict(topic_id="test", meta={"thesis_claim_id":"C1"}, review_due="2026-02-01",
                 confidence=dict(stale=True, effective_label="低"),
                 sources=[dict(source_id=s, published_at=date, status="active")
                          for s, date in [("S1","2026-01-01"),("S2","2026-12-20")]],
                 claims=[dict(status="active", claim_id="C"+i, supporting_source_ids=["S"+i],
                              contrary_source_ids=[], label="verified") for i in ("1","2")],
                 monitoring=[dict(status="active", monitor_id="T1", claim_ids=["C2"])])
        p = dict(kind="技術商業化", question="何時出貨？", known="區分驗收", thesis="C1", edition="2026-01-01")
        row = rr.decision(t, p, {("test","T1"):"2027-01-10"}, dt.date(2026,12,28))
        self.assertEqual((row["anchor"], row["newest"]), ("2026-01-01","2026-12-20"))
        self.assertEqual((row["linked"],row["status"]), (0,"核心待重核"))
        self.assertTrue(row["legacy"])
        self.assertIsNone(rr.decision(t, dict(p,kind="政策法規"), {("test","T1"):"2027-01-10"},
                                     dt.date(2026,12,28))["due"])

    def test_no_automatic_or_cross_period_close(self):
        row = dict(topic_id="demo", monitor_id="T5", date="2026-12-28", action="open",
                   stock="2327", period="2026 Q2", due="2026-11-25", receipt="")
        today = dt.date(2026, 12, 28)
        pairs = {("demo", "T5"): "2027-01-04"}
        self.assertEqual(rr.obligations([row], pairs, today), [row])
        close = dict(row, action="close", receipt="b"*64)
        with patch.object(rr, "signed", return_value=False), self.assertRaises(ValueError):
            rr.obligations([row, close], pairs, today, 1)
        for change in (dict(period="2026 Q3"), dict(due="2027-01-04"), dict(receipt="")):
            with self.assertRaises(ValueError):
                rr.obligations([row, dict(close, **change)], pairs, today, 1)
        with patch.object(rr, "signed", return_value=True):
            other = dict(row, stock="6488")
            self.assertEqual(rr.obligations([row, other, close], pairs, today, 2), [other])

    def test_retirement_cannot_bury_unfinished_work(self):
        with self.assertRaises(ValueError):
            rr.obligations([dict(topic_id="demo", monitor_id="T5", date="2026-12-28",
                action="open", stock="2327", period="2026 Q2", due="2026-11-25", receipt="")],
                {}, dt.date(2026, 12, 28))
