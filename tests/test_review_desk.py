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
    def test_split_receipts_expire_without_changing_parent(self):
        parts = [dict(state="有依據"), dict(state="待驗證")]
        history = {("k","T1"): dict(parts=parts, review="R1")}
        for review, due, expected in [("R1","2027-01-01",{"有依據":1,"待驗證":1}),
                                      ("R2","2027-01-01",{"待重核":2}),
                                      ("R1","2026-12-28",{"待重核":2})]:
            parent = dict(monitor="T1", gap="分項追蹤", due=due, review=review)
            row = parent.copy()
            self.assertEqual(links.attach_parts({"k":[row]}, history, dt.date(2026,12,28)), expected)
            row.pop("split")
            self.assertEqual(row, parent)
        with self.assertRaises(ValueError):
            links.attach_parts({"k":[row]}, {}, dt.date(2026,12,28))

    def test_parts_require_exact_receipt_and_stable_id(self):
        import json
        import tempfile
        day = dt.date(2026,12,28)
        record = dict(topic="k", monitor="T1", review="R1", reason="限實驗室",
                      sources=[dict(locator="表一", url="https://example.org")], priority=1,
                      parts=[dict(id="T1.1",test="送樣",state="有依據",source=1),
                             dict(id="T1.2",test="驗收",state="待驗證")])
        reviews = [dict(topic_id="k", monitor_id="T1", review_id="R1", checked_at=day.isoformat())]
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)/"2026-12-28-01.json"
            path.write_text(json.dumps([record]), encoding="utf8")
            with self.assertRaises(ValueError):
                links.split_history(day, [], path.parent)
            self.assertEqual(len(links.split_history(day, reviews, path.parent)), 1)
            record["parts"][1]["test"] = "簽約"
            (path.parent/"2026-12-28-02.json").write_text(json.dumps([record]), encoding="utf8")
            with self.assertRaises(ValueError):
                links.split_history(day, reviews, path.parent)

    def test_ruling_cannot_renew_evidence_or_roll_forward(self):
        base = dict(thesis="C1", anchor="2026-02-01", edition="2026-12-28",
                    status="核心待重核", due="2026-05-02", coreCheck="2027-02-01")
        core = dict(claim="C1", anchor=base["anchor"], priority=1, why="對照", ruling="限量",
                    until="2027-01-01")
        record = dict(id="x", core=core, checked=base["edition"], action="縮限",
                      sources=[dict(date="2026-11-01")])
        for date, expected in [("2026-12-28", "已重核・縮限推論"), ("2027-01-01", "核心待重核")]:
            row = base.copy()
            rr.adjudicate(row, record, dt.date.fromisoformat(date))
            self.assertEqual(row["status"], expected)
            self.assertEqual((row["anchor"], row["due"]), (base["anchor"], base["due"]))
        for changes in (dict(core=dict(core, claim="C2")), dict(sources=[dict(date="2027-01-03")])):
            with self.assertRaises(ValueError):
                rr.adjudicate(base.copy(), dict(record, **changes), dt.date(2026,12,28))

    def test_claim_clocks_and_monitor_keys_are_local(self):
        t = dict(claims=[dict(claim_id="C1", status="active", label="verified",
                              supporting_source_ids=["S1"], contrary_source_ids=[]),
                         dict(claim_id="C2", status="active", label="inference",
                              supporting_source_ids=["S2"], contrary_source_ids=["S1"])],
                 sources=[dict(source_id="S1", status="active", published_at="2026-01-01"),
                          dict(source_id="S2", status="active", published_at="2026-12-15")])
        rows = rr.claim_map(t, dt.date(2026,12,28), "技術商業化",
                            [dict(claims=["C2"], monitor="T9")])
        self.assertEqual((rows["C1"]["pending"], rows["C1"]["watch"]), (True, []))
        self.assertEqual((rows["C2"]["pending"], rows["C2"]["watch"]), (False, ["T9"]))
        self.assertEqual(rows["C2"]["contrary"], ["S1"])

    def test_decisions_cover_the_current_publication(self):
        import json
        lib, _ = json.JSONDecoder().raw_decode((ROOT/"research.html").read_text(
            encoding="utf8").split("const LIB=",1)[1])
        desk = lib["reviewDesk"]
        self.assertEqual(sum(map(len,desk["checks"]["rows"].values())),desk["monitors"])
        for key, row in desk["topics"].items():
            self.assertIn(row["thesis"],row["claims"])
            self.assertTrue(all(row[k] for k in ("known","change","unknown","watch")))
            self.assertEqual(len(desk["checks"]["rows"][key]),row["monitorCount"])
        rr.attach_questions(lib)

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
