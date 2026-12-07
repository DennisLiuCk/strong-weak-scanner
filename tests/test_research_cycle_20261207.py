"""A new lease at another site cannot close the original delivery monitor."""
import csv
import hashlib
import json
import unittest
from test_research_cycle_20261012 import ROOT, records
from test_research_cycle_20261019 import keyed
from test_research_cycle_20261130 import PENDING

TOPIC='notes/research_topics/2026-09-10_dc_phase_delivery.md'
GRAPH='notes/knowledge_graph/dc_phase_delivery.md'
RADAR='notes/research_candidates/2026-09-13_verification_gaps.md'


class ResearchCycleDecember7Test(unittest.TestCase):
    def rows(self):
        with (ROOT/'notes/research_method_reviews/monitor_reviews.csv').open(encoding='utf8',newline='') as stream:
            return [r for r in csv.DictReader(stream) if r['checked_at']=='2026-12-07']

    def test_due_cohort_does_not_reschedule_unfinished_formal_work(self):
        rows=self.rows()
        pairs={r['topic_id']+'#'+r['monitor_id'] for r in rows}
        self.assertEqual((len(rows),len(pairs)),(37,37))
        self.assertFalse(pairs&PENDING)
        self.assertEqual(hashlib.sha256('\n'.join(sorted(pairs|PENDING)).encode()).hexdigest(),
                         '726def8b5832336cf6d8fc86a8fb2e1c9a218c3a1c57ec6e27926e9fe304e742')
        for row in rows:
            self.assertIn('原有效期限',row['notes'])

    def test_new_lease_preserves_term_and_capacity_definitions(self):
        claims=keyed(TOPIC,'research_claim','claim_id')
        self.assertEqual([claims[k]['label'] for k in ('C13','C14','C15')],
                         ['verified','verified','unverified'])
        for value in ('18年','72億美元','每年3%','未具名'):
            self.assertIn(value,claims['C13']['claim'])
        self.assertIn('不是當期營收',claims['C13']['boundary'])
        self.assertIn('公用電力',claims['C14']['claim'])
        self.assertIn('2027Q2',claims['C14']['claim'])
        self.assertIn('不命中原T1/T2',claims['C14']['boundary'])

    def test_primary_html_scope_is_not_the_complete_lease(self):
        source=keyed(TOPIC,'research_source','source_id')['S12']
        self.assertEqual((source['published_at'],source['accepted_at']),('2026-12-01','2026-12-07'))
        self.assertIn('5ec7e654c337bb78f9a3d0416060800499ce2c9cca2d6c26577815e39e8e6cd5',source['locator'])
        self.assertIn('未完成所連簡報與正式合約附件核對',source['limitation'])
        self.assertEqual(source['independence_group'],'hut8-beacon-point')

    def test_new_project_gets_separate_monitor_without_relaxing_old_conditions(self):
        monitors=keyed(TOPIC,'monitoring_item','monitor_id')
        self.assertEqual(monitors['T1']['next_check'],'2026-10-10')
        self.assertEqual(monitors['T2']['next_check'],'2026-11-10')
        self.assertEqual(monitors['T3']['next_check'],'2026-12-14')
        self.assertIn('新案',monitors['T3']['trigger'])
        old=[r for r in self.rows() if r['topic_id']=='MI-2026-09-10-DC-PHASE-DELIVERY']
        self.assertEqual({r['monitor_id'] for r in old},{'T1','T2'})
        self.assertTrue(all(r['result']=='not_yet_testable' for r in old))

    def test_old_edges_and_thesis_clock_are_not_refreshed(self):
        edges=keyed(GRAPH,'knowledge_edge','edge_id')
        for ident in ('KG-DCP-C01','KG-DCP-I04'):
            self.assertEqual((edges[ident]['as_of'],edges[ident]['review_due']),('2026-11-04','2026-12-07'))
            self.assertNotIn('#C13',edges[ident]['claim_refs'])
        new=edges['KG-DCP-C02']
        self.assertEqual((new['commercial_stage'],new['materiality'],new['exclusivity']),
                         ('planned','named_product','unknown'))
        self.assertIn('不能刷新Beacon Point',new['boundary'])
        meta=records(TOPIC,'research_topic')[0]
        self.assertEqual((meta['last_reviewed_at'],meta['review_due'],meta['thesis_claim_id']),
                         ('2026-09-10','2026-10-10','C1'))

    def test_candidate_ranks_and_first_rejections_remain_frozen(self):
        radar=records(RADAR,'research_radar')[0]
        self.assertEqual(radar['selection_cycle_id'],'RS-2026-09-13-01')
        candidates=records(RADAR,'research_candidate')
        self.assertEqual([(c['rank'],c['status']) for c in candidates],
                         [('1','watch'),('2','watch'),('3','watch')])
        text=(ROOT/RADAR).read_text(encoding='utf8')
        for marker in ('12/16的00:00–01:00','不保證會後公開附件','不執行第三方程式','完整方法回溯已於12/2完成'):
            self.assertIn(marker,text)

    def test_zero_matches_is_not_complete_window_coverage(self):
        with (ROOT/'notes/research_topics/scan_log.csv').open(encoding='utf8',newline='') as stream:
            row=next(r for r in csv.DictReader(stream) if r['scan_id']=='scan-2026-12-07-site-and-validation-boundaries')
        self.assertEqual(row['scope'],'partial')
        for marker in ('只觀測12/6','均缺12/3','未命中不等窗口零公告','保留原11/25到期'):
            self.assertIn(marker,row['coverage_note'])

    def test_snapshot_is_append_only_and_not_a_success_rate(self):
        current=json.loads((ROOT/'notes/research_method_reviews/2026-12-07_01.json').read_text(encoding='utf8'))
        prior=json.loads((ROOT/'notes/research_method_reviews/2026-12-02_01.json').read_text(encoding='utf8'))
        self.assertEqual(current['corrections']['monitorReviewEvents']-prior['corrections']['monitorReviewEvents'],37)
        self.assertEqual(current['monitors']['dueOrOverdue'],3)
        self.assertEqual(current['graphs']['activeEdges']-prior['graphs']['activeEdges'],1)
        self.assertFalse(current['calibration']['descriptiveBreakdownReady'])


if __name__=='__main__':
    unittest.main()
