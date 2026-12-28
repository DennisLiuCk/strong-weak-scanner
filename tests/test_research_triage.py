import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import research_triage as tri


class Triage(unittest.TestCase):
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
