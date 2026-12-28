import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'scripts'))
import research_ops as ops
import research_changes


class ResearchOpsTest(unittest.TestCase):
    def test_december_recheck_cohort_is_exhaustive_and_ranked_once(self):
        rows = []
        for batch in ('01', '02'):
            path = ROOT / 'notes/research_rechecks' / f'2026-12-28-{batch}.json'
            rows.extend(json.loads(path.read_text(encoding='utf8')))
        self.assertEqual(sorted(r['rank'] for r in rows), list(range(1, 51)))
        self.assertEqual(len({r['id'] for r in rows if r['id'].startswith('topic-MI-')}), 42)
        self.assertEqual(len({r['id'] for r in rows if r['id'].startswith('formal-')}), 8)
        self.assertTrue(all(r['checked'] == '2026-12-28' and r['limit'] and r['next'] for r in rows))

    def test_conflict_review_keeps_signed_status_and_does_not_follow_newer_edition(self):
        html = (ROOT/'research.html').read_text(encoding='utf8')
        lib, _ = json.JSONDecoder().raw_decode(html.split('const LIB=', 1)[1])
        rows = json.loads((ROOT/'notes/research_rechecks/2026-12-28-01.json').read_text(encoding='utf8'))
        self.assertEqual(len({r['id'] for r in rows if r.get('pack')}), 8)
        articles = [{'id':r['id'], 'date':'2026-12-28'} for r in rows]
        obj = dict(articles=articles, asOf='2026-12-28', researchOps={})
        ops.rechecks(obj)
        self.assertEqual([a['recheck']['rank'] for a in articles], list(range(1,12)))
        for a in lib['articles']:
            if a.get('recheck'):
                self.assertIn(a['id'], lib['researchOps']['rechecks'])
                self.assertGreaterEqual(a['recheck']['checked'], a['date'])
        obj['articles'] = [{'id':'formal-2344','date':'2026-12-29'}]
        obj['asOf'] = '2026-12-29'
        ops.rechecks(obj)
        self.assertNotIn('recheck', obj['articles'][0])

    def test_source_change_not_adoption(self):
        base = dict(id="a", **{"from":"x", "to":"y"}, claimRefs=["C1"])
        ref = dict(base, claimRefs=["C2"])
        self.assertEqual(research_changes.compare({"a":base},{"a":ref}),{"a":"引用變動，判定未變"})
        self.assertEqual(research_changes.compare({}, {"a":ref}), {"a":"新收錄"})
        self.assertEqual(research_changes.compare({"a":ref}, {}), {"a":"已移除"})
        self.assertIn("商業階段", research_changes.compare({"a":base},{"a":dict(ref,commercialStageLabel="生產")})["a"])

    def test_dispatch_does_not_carry_old_editorial_copy_to_new_update(self):
        html = (ROOT/'research.html').read_text(encoding="utf8")
        lib,_ = json.JSONDecoder().raw_decode(html.split("const LIB=",1)[1])
        tagged = next(a for a in lib["articles"] if a['id']=="event-tsmc-2026q3")
        tagged['date']="2099-01-01"
        lib['asOf']="2099-01-01"
        recent = {}
        ops.editorial(lib,recent)
        self.assertFalse(tagged['dispatch']['authored'])
        self.assertEqual([x["id"] for x in recent["week"]],[tagged["id"]])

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
