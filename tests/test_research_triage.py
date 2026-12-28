import sys
import json
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import research_triage as tri


class Triage(unittest.TestCase):
    def test_expiry_requires_both_original_decisions(self):
        history = [dict(date="2026-07-12", to="open", review_due="2026-08-31"),
                   dict(date=tri.DAY, to="expired_unresolved", evidence="official",
                        evidence_published_at="2026-07-29")]
        report = dict(quality_invalid=False, hypotheses=[dict(id="H1", transitions=history)])
        self.assertFalse(tri.expired_pair(report, tri.DAY, "official"))
        report["hypotheses"].append(dict(id="H2", transitions=history))
        self.assertTrue(tri.expired_pair(report, tri.DAY, "official"))
        self.assertFalse(tri.expired_pair(report, "2026-12-27", "official"))
        history[-1]["evidence_published_at"] = "2026-09-01"
        self.assertFalse(tri.expired_pair(report, tri.DAY, "official"))

    def test_dependencies_only_trigger_work(self):
        pairs = list(tri.plan())
        rows = [dict(r, state="待驗證", active=False) for r, _ in pairs]
        for row, (_, rule) in zip(rows[89:], pairs[89:]):
            tri.conditional(row, rule)
        self.assertEqual(sum(bool(r.get("needs")) for r in rows), 33)
        for rank in (76, 77):
            rows[rank-1].update(state="新紀錄・有依據", checked="2027-03-01")
            tri.dependencies(rows)
            self.assertEqual(rows[142]["active"], rank == 77)
        self.assertNotIn("有依據", rows[142]["state"])
        rows[142].update(state="查無新增", active=False, lastChecked="2027-03-02")
        tri.dependencies(rows)
        self.assertFalse(rows[142]["active"])
        with self.assertRaises(ValueError):
            tri.conditional(rows[89], dict(needs=[90], next="循環"))
        rows[89]["needs"] = [12]
        with self.assertRaises(ValueError):
            tri.dependencies(rows)

    def test_window_and_signals(self):
        row, rule = list(tri.plan())[73]
        row["checked"] = tri.DAY
        tri.milestone(row, rule, "2026-12-31")
        self.assertFalse(row["active"])
        self.assertEqual(row["state"], "待前置目標")
        tri.milestone(row, rule, "2027-01-01")
        self.assertTrue(row["active"])
        with tempfile.TemporaryDirectory() as tmp:
            event = dict(rank=74, topic=row["topic"], id=row["id"], url=rule["url"],
                         locator="查核範圍", action="查無新增")
            def write(day, action):
                (Path(tmp)/(day+"-01.json")).write_text(
                    json.dumps([dict(event, action=action)]), encoding="utf8")
            write("2026-12-30", "查無新增")
            write("2027-01-02", "查無新增")
            write("2027-01-03", "反證線索")
            write("2027-01-04", "查無新增")
            for d, flag in enumerate([True, False, True], 1):
                tri.signals([row], f"2027-01-0{d}", Path(tmp))
                self.assertEqual(row["active"], flag)
            with self.assertRaises(ValueError):
                tri.signals([row], "2027-01-04", Path(tmp))

    def test_fixed_keys(self):
        rows = list(tri.plan())
        self.assertEqual(len(rows), 183)
        self.assertEqual([sum(r["tier"] == n for r, _ in rows) for n in range(4)], [41,17,31,94])
        self.assertTrue(all(r["old"] == "待驗證" for r, _ in rows))
        self.assertFalse(tri.evaluate([], {}, "2026-12-27"))

    def test_withdrawn_and_logic(self):
        pairs = list(tri.plan())
        row, rule = pairs[0]
        tri.redesign(row, rule, dict(claims=[], sources=[]))
        self.assertTrue(row["active"])
        self.assertNotIn("routes", row)
        row, rule = pairs[11]
        self.assertEqual(rule["rule"], "或")
        with self.assertRaises(ValueError):
            tri.redesign(row, dict(rule, tests=["出貨"]), {})

    def test_route_is_not_verification(self):
        pairs = list(tri.plan())[41:58]
        for row, rule in pairs:
            tri.paired(row, rule)
            self.assertFalse(row["active"])
            self.assertNotIn("claim", row)
        self.assertEqual(pairs[14][0]["state"], "個案稅號已定位")
        rule["routes"][0]["status"] = "受阻"
        tri.paired(row, rule)
        self.assertTrue(row["active"])
        with self.assertRaises(ValueError):
            tri.paired(row, dict(rule, routes=rule["routes"]*2))
