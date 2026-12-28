import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'scripts'))
import research_ops as ops


class ResearchOpsTest(unittest.TestCase):
    def test_denominators_and_exclusions(self):
        a = dict(Revenue=200, GrossProfit=40)
        b = dict(Revenue=100, GrossProfit=30)
        self.assertEqual(ops.changes(a,b), dict(revenueYoY=100, grossMarginPP=-10, priority=True))
        for row in (dict(b, Revenue=0), dict(b, Revenue=-1), {}, dict(b, Revenue=float('nan'))):
            self.assertIn("reason", ops.changes(a,row))
        self.assertNotIn("grossMarginPP", ops.changes(a,b,True))
        self.assertEqual(ops.quarter("2026-09-30"), "2026Q3")

    def test_all_companies_and_review_deadlines(self):
        html = (ROOT/'research.html').read_text(encoding="utf8")
        lib,_ = json.JSONDecoder().raw_decode(html.split("const LIB=",1)[1])
        o = lib['researchOps']
        companies = {r['stock']:r for r in o['quarter']['companies']}
        self.assertEqual(set(companies), {a['stockIds'][0] for a in lib['articles'] if a['type']=='formal_note'})
        for item in o['discovery']:
            self.assertTrue(all('reason' not in companies[s] for s in item['stocks']))
        self.assertTrue(all(t['action']!='待分流' for t in o['topics']))
        for graph in lib['knowledgeGraph']['graphs']:
            for edge in graph['edges']:
                self.assertLessEqual(edge['triageDue'],edge['reviewDue'])
