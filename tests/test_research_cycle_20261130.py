"""A formal interface contract is not a passed board or a financial result."""
import csv
import hashlib
import json
import unittest
from collections import Counter
from test_research_cycle_20261012 import ROOT, records
from test_research_cycle_20261019 import keyed

PCB = 'notes/research_topics/2026-08-12_224g_pcb_qualification_chain.md'
PCIE = 'notes/research_topics/2026-08-03_pcie6_compliance_ladder.md'
PANEL = 'notes/research_topics/2026-08-02_panel_level_packaging_readiness.md'
GRAPH = 'notes/knowledge_graph/224g_pcb_qualification_chain.md'
PENDING = {
    'MI-2026-07-29-PRIORITY-Q2-DISCLOSURES#T9',
    'MI-2026-07-30-YAGEO-Q2-EARNINGS-CALL#T5',
    'MI-2026-07-31-MISSED-PRIORITY-Q2#T11',
}


class ResearchCycleNovember30Test(unittest.TestCase):
    def test_due_cohort_is_closed_without_snoozing_unfinished_reviews(self):
        with (ROOT/'notes/research_method_reviews/monitor_reviews.csv').open(encoding='utf8', newline='') as stream:
            rows = [r for r in csv.DictReader(stream) if r['review_id'].startswith('MR-2026-11-30-')]
        pairs = {r['topic_id']+'#'+r['monitor_id'] for r in rows}
        self.assertEqual((len(rows),len(pairs)),(29,29))
        self.assertFalse(pairs & PENDING)
        self.assertEqual(hashlib.sha256('\n'.join(sorted(pairs | PENDING)).encode()).hexdigest(),
                         '95822507e26303a04f60347e490928ab1ecde0e962b898f84a4e4bbeee88736f')
        self.assertEqual(Counter(r['result'] for r in rows),
                         {'new_support':1,'no_new_evidence':3,'not_yet_testable':25})
        for row in rows:
            self.assertIn('原有效期限',row['notes'])
            if row['result']=='new_support':
                self.assertEqual(row['topic_id']+'#'+row['monitor_id'],
                                 'MI-2026-08-12-224G-PCB-QUALIFICATION-CHAIN#T1')
                self.assertEqual((row['evidence_source_ids'],row['claim_action']),('S20','new_claim'))
            else:
                self.assertEqual((row['evidence_source_ids'],row['claim_action']),('','none'))

    def test_formal_oif_branch_does_not_require_or_imply_board_acceptance(self):
        source = keyed(PCB,'research_source','source_id')['S20']
        self.assertEqual((source['published_at'],source['independence_group']),('2026-11-13','oif'))
        self.assertIn('4a5b04454048ab490d5affaaafef221991c2856cb6b75d9e9f078eee28eb3f21',source['locator'])
        claims = keyed(PCB,'research_claim','claim_id')
        self.assertEqual((claims['C20']['label'],claims['C21']['label'],claims['C9']['label']),
                         ('verified','verified','unverified'))
        for marker in ('500mm','1000mm','5×10⁻⁶','10⁻⁴','10⁻¹⁵'):
            self.assertIn(marker,claims['C21']['claim'])
        self.assertIn('不推IEEE／IPC也完成',claims['C20']['boundary'])
        self.assertIn('或 OIF',keyed(PCB,'monitoring_item','monitor_id')['T1']['trigger'])

    def test_only_the_two_oif_technical_edges_move_forward(self):
        edges = keyed(GRAPH,'knowledge_edge','edge_id')
        for ident in ('KG-224GPCB-I03','KG-224GPCB-I13'):
            edge = edges[ident]
            self.assertEqual((edge['as_of'],edge['review_due'],edge['commercial_stage']),
                             ('2026-11-13','2026-12-30','ecosystem'))
            self.assertIn('#C20',edge['claim_refs'])
            self.assertEqual(edge['materiality'],'adjacent')
        for ident in ('KG-224GPCB-C01','KG-224GPCB-C02','KG-224GPCB-I16','KG-224GPCB-I17','KG-224GPCB-I18'):
            self.assertLess(edges[ident]['as_of'],'2026-11-13')
            self.assertNotIn('#C20',edges[ident]['claim_refs'])

    def test_lam_series_shipments_are_not_panel_tool_counts(self):
        claims = keyed(PANEL,'research_claim','claim_id')
        self.assertEqual((claims['C21']['label'],claims['C22']['label']),('verified','inference'))
        self.assertIn('超過500台',claims['C21']['claim'])
        self.assertIn('不能稱為500台panel工具',claims['C21']['boundary'])
        self.assertIn('累積統計起點未披露',claims['C21']['basis'])
        self.assertIn('不是斷言面板工具出貨為零',claims['C22']['boundary'])

    def test_apex_planned_availability_is_not_customer_acceptance(self):
        claims = keyed(PCIE,'research_claim','claim_id')
        self.assertEqual((claims['C29']['label'],claims['C30']['label']),('verified','inference'))
        text = json.dumps([claims['C29'],claims['C30']],ensure_ascii=False)
        for marker in ('2027','客戶','Gen6'):
            self.assertIn(marker,text)
        source = keyed(PCIE,'research_source','source_id')['S21']
        self.assertEqual(source['independence_group'],'astera-labs')
        self.assertIn('36e465f89aa8e425de94c95bd7c4057be7f653f68aaed0f43dad27f8343a6503',source['locator'])

    def test_partial_event_scan_is_not_full_market_or_full_filing_verification(self):
        with (ROOT/'notes/research_topics/scan_log.csv').open(encoding='utf8',newline='') as stream:
            row = next(r for r in csv.DictReader(stream) if r['scan_id']=='scan-2026-11-30-standard-contract-and-product-scope')
        self.assertEqual(row['scope'],'partial')
        for marker in ('只觀測11/29','均缺11/28及11/30','1found但未讀原PDF','保留原11/25到期','未評分未升格'):
            self.assertIn(marker,row['coverage_note'])

    def test_radar_and_main_thesis_clocks_are_not_refreshed_by_side_updates(self):
        path='notes/research_candidates/2026-09-13_verification_gaps.md'
        self.assertEqual(records(path,'research_radar')[0]['selection_cycle_id'],'RS-2026-09-13-01')
        candidates=keyed(path,'research_candidate','candidate_id')
        for rank,ident in enumerate(('RC-800V-SSCB-FAULT-ISOLATION','RC-HBFSIM-MODEL-VALIDATION','RC-GLASS-CORE-CUSTOMER-RELEASE'),1):
            self.assertEqual((candidates[ident]['rank'],candidates[ident]['status']),(str(rank),'watch'))
        for path in (PCB,PCIE,PANEL):
            meta=records(path,'research_topic')[0]
            self.assertLess(meta['last_reviewed_at'],'2026-11-30')
            self.assertLess(meta['review_due'],'2026-11-30')

    def test_snapshot_counts_only_the_narrow_support_and_keeps_staleness(self):
        before=json.loads((ROOT/'notes/research_method_reviews/2026-11-28_02.json').read_text(encoding='utf8'))
        after=json.loads((ROOT/'notes/research_method_reviews/2026-11-30_01.json').read_text(encoding='utf8'))
        self.assertEqual(after['corrections']['monitorReviewEvents']-before['corrections']['monitorReviewEvents'],29)
        for result,delta in [('new_support',1),('new_contrary',0),('no_new_evidence',3),('not_yet_testable',25)]:
            self.assertEqual(after['corrections']['resultCounts'][result]-before['corrections']['resultCounts'][result],delta)
        self.assertEqual((after['claims']['active'],after['monitors']['active'],after['monitors']['dueOrOverdue']),(1023,188,3))
        self.assertEqual(after['freshness'],{'staleTopics':42,'staleEdges':874})
        self.assertFalse(after['calibration']['descriptiveBreakdownReady'])


if __name__=='__main__':
    unittest.main()
