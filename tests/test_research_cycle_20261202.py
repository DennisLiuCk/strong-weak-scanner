"""Case identity and product identity constrain evidence, clocks and graph edges."""
import csv
import hashlib
import json
import unittest
from collections import Counter
from test_research_cycle_20261012 import ROOT, records
from test_research_cycle_20261019 import keyed
from test_research_cycle_20261130 import PENDING

POLICY='notes/research_topics/2026-07-23_us_section_301_taiwan.md'
HELIOS='notes/research_topics/2026-08-02_amd_helios_deployment_ladder.md'
MONTH='notes/research_method_reviews/2026-12-02_monthly_case_product_identity.md'

class ResearchCycleDecember2Test(unittest.TestCase):
    def reviews(self):
        with (ROOT/'notes/research_method_reviews/monitor_reviews.csv').open(encoding='utf8',newline='') as stream:
            return list(csv.DictReader(stream))

    def test_frozen_due_population_preserves_unfinished_formal_work(self):
        rows=[r for r in self.reviews() if r['checked_at']=='2026-12-02']
        pairs={r['topic_id']+'#'+r['monitor_id'] for r in rows}
        self.assertEqual((len(rows),len(pairs)),(52,52))
        self.assertFalse(pairs&PENDING)
        self.assertEqual(hashlib.sha256('\n'.join(sorted(pairs|PENDING)).encode()).hexdigest(),
                         '432fd36ef812d0ce433905b58a9c635723501c8f7dc3e20c291aff6051b88079')
        self.assertEqual(Counter(r['result'] for r in rows),
                         {'new_support':1,'no_new_evidence':4,'not_yet_testable':47})
        for row in rows:
            self.assertIn('原有效期限',row['notes'])
            if row['result']=='new_support':
                self.assertEqual(row['topic_id']+'#'+row['monitor_id'],
                                 'MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER#T6')

    def test_november_events_are_not_independent_hits(self):
        rows=[r for r in self.reviews() if '2026-11-01'<=r['checked_at']<='2026-11-30']
        self.assertEqual(len(rows),396)
        self.assertEqual(len({r['checked_at'] for r in rows}),12)
        self.assertEqual(len({(r['topic_id'],r['monitor_id']) for r in rows}),176)
        self.assertEqual(Counter(r['result'] for r in rows),
                         {'not_yet_testable':367,'no_new_evidence':17,'new_support':12})

    def test_policy_proposal_does_not_replace_forced_labor_action(self):
        claims=keyed(POLICY,'research_claim','claim_id')
        self.assertEqual([claims[c]['label'] for c in ('C22','C23','C24')],
                         ['verified','verified','unverified'])
        self.assertIn('現行諮商與承諾被認定不滿意',claims['C23']['claim'])
        self.assertNotIn('諮商或承諾',claims['C23']['claim'])
        self.assertIn('15%扣除MFN及既有Section 301',claims['C23']['claim'])
        self.assertIn('25%扣除既有Section 301',claims['C23']['claim'])
        sources=keyed(POLICY,'research_source','source_id')
        self.assertEqual(len({sources[s]['independence_group'] for s in ('S24','S25','S26')}),1)
        self.assertIn('預刊',sources['S24']['limitation'])
        self.assertIn('9b5715ac1866664530fe81f0e5df6212a01a2e6b4135e4c7b77b23f017c6c888',sources['S24']['locator'])
        rows=[r for r in self.reviews() if r['review_id']=='MR-2026-12-02-ROOT-002']
        self.assertEqual(rows[0]['result'],'not_yet_testable')
        self.assertIn('T7',keyed(POLICY,'monitoring_item','monitor_id'))

    def test_brand_shipment_is_not_independent_customer_acceptance(self):
        sources=keyed(HELIOS,'research_source','source_id')
        self.assertEqual(sources['S36']['independence_group'],sources['S37']['independence_group'])
        self.assertIn('未取得可重算雜湊',sources['S37']['locator'])
        claims=keyed(HELIOS,'research_claim','claim_id')
        self.assertIn('OR分支',claims['C40']['boundary'])
        self.assertIn('不代表客戶驗收',claims['C40']['boundary'])
        self.assertIn('2027',claims['C41']['claim'])
        self.assertIn('Helion',claims['C41']['boundary'])

    def test_only_hpe_direct_edge_gets_new_shipment(self):
        edges=keyed('notes/knowledge_graph/amd_helios.md','knowledge_edge','edge_id')
        edge=edges['KG-HEL-C17']
        self.assertEqual((edge['from_id'],edge['commercial_stage'],edge['materiality']),
                         ('company:hpe','shipment','named_product'))
        self.assertEqual(edge['exclusivity'],'unknown')
        self.assertIn('#C40',edge['claim_refs'])
        for ident in ('KG-HEL-C02','KG-HEL-C05','KG-HEL-C06','KG-HEL-C07','KG-HEL-C08','KG-HEL-C16'):
            self.assertLess(edges[ident]['as_of'],'2026-12-02')
            self.assertNotIn('#C40',edges[ident]['claim_refs'])
        policy=keyed('notes/knowledge_graph/section301_taiwan_exposure.md','knowledge_edge','edge_id')
        self.assertIn('#C22',policy['KG-S301-I01']['claim_refs'])
        self.assertNotEqual(policy['KG-S301-I01']['materiality'],'financial')

    def test_side_updates_do_not_refresh_main_theses(self):
        for path in (POLICY,HELIOS):
            meta=records(path,'research_topic')[0]
            self.assertLess(meta['last_reviewed_at'],'2026-12-02')
            self.assertLess(meta['review_due'],'2026-12-02')
        radar='notes/research_candidates/2026-09-13_verification_gaps.md'
        self.assertEqual(records(radar,'research_radar')[0]['selection_cycle_id'],'RS-2026-09-13-01')
        candidates=keyed(radar,'research_candidate','candidate_id')
        for rank,ident in enumerate(('RC-800V-SSCB-FAULT-ISOLATION','RC-HBFSIM-MODEL-VALIDATION','RC-GLASS-CORE-CUSTOMER-RELEASE'),1):
            self.assertEqual((candidates[ident]['rank'],candidates[ident]['status']),(str(rank),'watch'))

    def test_partial_scan_does_not_certify_filings_or_full_window(self):
        with (ROOT/'notes/research_topics/scan_log.csv').open(encoding='utf8',newline='') as stream:
            row=next(r for r in csv.DictReader(stream) if r['scan_id']=='scan-2026-12-02-case-product-and-monthly-review')
        self.assertEqual(row['scope'],'partial')
        for marker in ('只觀測12/1','均缺11/30及12/2','15found但未逐件讀原PDF','保留原11/25到期','未評分未升格'):
            self.assertIn(marker,row['coverage_note'])

    def test_monthly_snapshot_and_manual_independence_boundaries(self):
        snapshot=json.loads((ROOT/'notes/research_method_reviews/2026-12-02_01.json').read_text(encoding='utf8'))
        self.assertEqual(snapshot['corrections']['monitorReviewEvents'],1467)
        self.assertEqual((snapshot['claims']['active'],snapshot['monitors']['active'],snapshot['monitors']['dueOrOverdue']),
                         (1028,189,3))
        self.assertEqual(snapshot['freshness'],{'staleTopics':42,'staleEdges':878})
        self.assertEqual(snapshot['graphs']['activeEdges'],905)
        self.assertFalse(snapshot['calibration']['descriptiveBreakdownReady'])
        doc=(ROOT/MONTH).read_text(encoding='utf8')
        for marker in ('PRIORITY-Q2 C15','YAGEO C5','MISSED-PRIORITY C19','GovInfo','不報支持率','未重下載四套歷史原件'):
            self.assertIn(marker,doc)

if __name__=='__main__':
    unittest.main()
