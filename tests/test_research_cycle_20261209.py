"""Formal publication, control opinions and financial amounts have separate clocks."""
import csv
import hashlib
import json
import unittest
from collections import Counter
from test_research_cycle_20261012 import ROOT, records
from test_research_cycle_20261019 import keyed
from test_research_cycle_20261130 import PENDING

POLICY='notes/research_topics/2026-07-23_us_section_301_taiwan.md'
CAPEX='notes/research_topics/2026-08-01_ai_capex_cash_conversion.md'
RADAR='notes/research_candidates/2026-09-13_verification_gaps.md'


class ResearchCycleDecember9Test(unittest.TestCase):
    def rows(self):
        with (ROOT/'notes/research_method_reviews/monitor_reviews.csv').open(encoding='utf8',newline='') as stream:
            return [r for r in csv.DictReader(stream) if r['checked_at']=='2026-12-09']

    def test_frozen_due_cohort_and_unperformed_formal_work(self):
        rows=self.rows()
        pairs={r['topic_id']+'#'+r['monitor_id'] for r in rows}
        self.assertEqual((len(rows),len(pairs)),(59,59))
        self.assertFalse(pairs&PENDING)
        self.assertEqual(hashlib.sha256('\n'.join(sorted(pairs|PENDING)).encode()).hexdigest(),
                         '39ad3480856b737284565f13ded0a38790fa487894909bf607a2a1984c57a00f')
        self.assertEqual(Counter(r['result'] for r in rows),{'not_yet_testable':58,'no_new_evidence':1})
        for row in rows:
            self.assertIn('原有效期限',row['notes'])
            self.assertEqual((row['evidence_source_ids'],row['claim_action']),('','none'))

    def test_nt10q_control_nonreliance_does_not_invent_restatement(self):
        claims=keyed(CAPEX,'research_claim','claim_id')
        self.assertEqual([claims[c]['label'] for c in ('C40','C41','C42')],['verified','verified','unverified'])
        self.assertIn('ICFR有效性部分',claims['C41']['claim'])
        self.assertIn('未造成先前已發布歷史合併財報錯報',claims['C41']['claim'])
        self.assertIn('整份財務查核意見作廢',claims['C41']['boundary'])
        self.assertIn('出口管制不是Section301關稅',claims['C42']['boundary'])
        for ident in ('C36','C37','C38','C39'):
            self.assertEqual(claims[ident]['as_of'],'2026-11-17')
            self.assertNotIn('S31',claims[ident]['supporting_source_ids'])
        monitors=keyed(CAPEX,'monitoring_item','monitor_id')
        self.assertEqual(monitors['T7']['next_check'],'2026-11-25')
        self.assertEqual(monitors['T8']['next_check'],'2026-12-11')
        self.assertIn('不是公司承諾',monitors['T8']['frequency_detail'])

    def test_sources_have_fixed_payloads_and_no_new_independent_issuer(self):
        capex=keyed(CAPEX,'research_source','source_id')
        self.assertEqual(capex['S31']['independence_group'],capex['S30']['independence_group'])
        self.assertIn('83b901ee0f04fe42194010d5c3416c4c58d3db5bafa9142031c3a3df1bf0a4fb',capex['S31']['locator'])
        self.assertIn('不是季報',capex['S31']['limitation'])
        policy=keyed(POLICY,'research_source','source_id')
        self.assertEqual(policy['S27']['independence_group'],policy['S24']['independence_group'])
        self.assertEqual((policy['S27']['published_at'],policy['S27']['accepted_at']),('2026-12-03','2026-12-09'))
        self.assertIn('未逐碼核附件',policy['S27']['limitation'])

    def test_publication_is_not_effective_duty_or_original_trigger_hit(self):
        claims=keyed(POLICY,'research_claim','claim_id')
        self.assertEqual(claims['C22']['as_of'],'2026-11-25')
        self.assertIn('不是新增提案稅率的生效命令',claims['C25']['claim'])
        monitor=keyed(POLICY,'monitoring_item','monitor_id')['T7']
        self.assertIn('正式刊登或修正版更動提案範圍',monitor['trigger'])
        row=next(r for r in self.rows() if r['review_id']=='MR-2026-12-09-POLICY-004')
        self.assertEqual(row['result'],'not_yet_testable')
        self.assertIn('刊登本身不放寬成新支持',row['notes'])

    def test_graph_updates_only_directly_supported_scope(self):
        capex=keyed('notes/knowledge_graph/ai_capex_cash_conversion.md','knowledge_edge','edge_id')['KG-ACC-C04']
        # Dec 12 accepted the later filed 10-Q; the Dec 9 source claims stay frozen.
        claims=keyed(CAPEX,'research_claim','claim_id')
        self.assertEqual(claims['C36']['as_of'],'2026-11-17')
        self.assertEqual(claims['C41']['as_of'],'2026-12-04')
        self.assertIn('#C44',capex['claim_refs'])
        self.assertIn('#C41',capex['claim_refs'])
        self.assertNotEqual(capex['materiality'],'financial')
        policy=keyed('notes/knowledge_graph/section301_taiwan_exposure.md','knowledge_edge','edge_id')
        self.assertEqual(policy['KG-S301-I01']['as_of'],'2026-12-03')
        self.assertIn('#C25',policy['KG-S301-I01']['claim_refs'])
        self.assertEqual(policy['KG-S301-C01']['as_of'],'2026-07-17')
        for path,last in ((POLICY,'2026-08-12'),(CAPEX,'2026-08-01')):
            meta=records(path,'research_topic')[0]
            self.assertEqual((meta['last_reviewed_at'],meta['review_due']),(last,'2026-08-15'))

    def test_candidates_remain_frozen_and_new_leads_are_not_promoted(self):
        radar=records(RADAR,'research_radar')[0]
        self.assertEqual(radar['selection_cycle_id'],'RS-2026-09-13-01')
        candidates=records(RADAR,'research_candidate')
        self.assertEqual([(c['rank'],c['status']) for c in candidates],[('1','watch'),('2','watch'),('3','watch')])
        text=(ROOT/RADAR).read_text(encoding='utf8')
        # Later completed reviews may schedule another check; the Dec 9 record must survive.
        history=text.split('## 12月9日',1)[1].split('## 12月12日',1)[0]
        for marker in ('12/23補共同鍵','SSCB12/16','HBFSim12/21尚未到期'):
            self.assertIn(marker,history)
        for candidate,original_due in zip(candidates,('2026-12-16','2026-12-21','2026-12-23')):
            with self.subTest(candidate=candidate['candidate_id']):
                self.assertGreaterEqual(candidate['next_check'],original_due)
        self.assertIn('不新增評分、文章或圖譜曝險',text)

    def test_failed_fetch_and_partial_scan_do_not_claim_validation(self):
        failed=next(r for r in self.rows() if r['review_id']=='MR-2026-12-09-COMPANY-004')
        self.assertIn('未取得',failed['notes'])
        self.assertIn('不能判新增',failed['notes'])
        with (ROOT/'notes/research_topics/scan_log.csv').open(encoding='utf8',newline='') as stream:
            scan=next(r for r in csv.DictReader(stream) if r['scan_id']=='scan-2026-12-09-filing-and-publication-boundaries')
        self.assertEqual(scan['scope'],'partial')
        for marker in ('只觀測12/8','兩市場均缺12/9','121配對只作索引','只記失敗與重試','保留原11/25到期'):
            self.assertIn(marker,scan['coverage_note'])

    def test_snapshot_is_append_only_not_calibration_or_monthly_rewrite(self):
        now=json.loads((ROOT/'notes/research_method_reviews/2026-12-09_01.json').read_text(encoding='utf8'))
        prior=json.loads((ROOT/'notes/research_method_reviews/2026-12-07_01.json').read_text(encoding='utf8'))
        self.assertEqual(now['corrections']['monitorReviewEvents']-prior['corrections']['monitorReviewEvents'],59)
        self.assertEqual(now['monitors']['dueOrOverdue'],3)
        self.assertEqual(now['claims']['active']-prior['claims']['active'],4)
        self.assertEqual(now['monitors']['active']-prior['monitors']['active'],1)
        self.assertEqual(now['graphs']['activeEdges'],prior['graphs']['activeEdges'])
        self.assertFalse(now['calibration']['descriptiveBreakdownReady'])


if __name__=='__main__':
    unittest.main()
