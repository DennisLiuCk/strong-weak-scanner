"""Later filing progress does not rewrite historical observations or close other branches."""
import csv
import hashlib
import json
import unittest
from collections import Counter
from test_research_cycle_20261012 import ROOT, records
from test_research_cycle_20261019 import keyed
from test_research_cycle_20261130 import PENDING

CAPEX='notes/research_topics/2026-08-01_ai_capex_cash_conversion.md'
RADAR='notes/research_candidates/2026-09-13_verification_gaps.md'


class ResearchCycleDecember12Test(unittest.TestCase):
    def rows(self):
        with (ROOT/'notes/research_method_reviews/monitor_reviews.csv').open(encoding='utf8',newline='') as stream:
            return [r for r in csv.DictReader(stream) if r['checked_at']=='2026-12-12']

    def test_frozen_due_set_keeps_unperformed_formal_signoffs(self):
        rows=self.rows()
        pairs={r['topic_id']+'#'+r['monitor_id'] for r in rows}
        self.assertEqual((len(rows),len(pairs)),(15,15))
        self.assertFalse(pairs&PENDING)
        self.assertEqual(Counter(r['result'] for r in rows),{'not_yet_testable':12,'new_support':3})
        self.assertEqual(hashlib.sha256('\n'.join(sorted(pairs|PENDING)).encode()).hexdigest(),
                         'dadee032e8fcc3b928a7f138fcd682a67edfd9bb57aaaf871f94cf1fa6a3f31f')
        for row in rows:
            self.assertIn('原有效期限',row['notes'])

    def test_filed_report_does_not_rewrite_true_historical_delay(self):
        claims=keyed(CAPEX,'research_claim','claim_id')
        self.assertEqual([claims[c]['as_of'] for c in ('C40','C41')],['2026-12-04']*2)
        self.assertTrue(all(claims[c]['status']=='active' for c in ('C40','C41')))
        self.assertEqual([claims[c]['label'] for c in ('C43','C44','C45','C46')],
                         ['verified','verified','verified','unverified'])
        self.assertIn('整改需經運作及測試',claims['C43']['claim'])
        self.assertIn('不是新增投資金額',claims['C44']['basis'])
        self.assertIn('107百萬美元',claims['C45']['boundary'])
        self.assertIn('不把潛在罰款當確定損失',claims['C46']['boundary'])

    def test_original_or_branches_and_remaining_lease_gap(self):
        rows={r['monitor_id']:r for r in self.rows() if r['topic_id']=='MI-2026-08-01-AI-CAPEX-CASH-CONVERSION'}
        self.assertEqual(rows['T5']['result'],'not_yet_testable')
        for ident in ('T7','T8'):
            self.assertEqual((rows[ident]['result'],rows[ident]['evidence_source_ids'],rows[ident]['claim_action']),
                             ('new_support','S32','new_claim'))
        monitors=keyed(CAPEX,'monitoring_item','monitor_id')
        self.assertEqual(monitors['T7']['next_check'],'2026-11-25')
        self.assertEqual(monitors['T8']['next_check'],'2026-12-11')
        self.assertIn('正式新文件逐項對回',monitors['T7']['trigger'])

    def test_source_bytes_scope_and_same_issuer_are_explicit(self):
        sources=keyed(CAPEX,'research_source','source_id')
        self.assertEqual(sources['S32']['independence_group'],sources['S30']['independence_group'])
        self.assertEqual((sources['S32']['published_at'],sources['S32']['accepted_at']),('2026-12-09','2026-12-12'))
        self.assertIn('373527af2fb6094b1fba6979301cb3c8dea9064f0121b7a4a4902b9fffc98c54',sources['S32']['locator'])
        self.assertIn('未核本期所有附件',sources['S32']['limitation'])

    def test_only_direct_graph_scope_moves(self):
        edges=keyed('notes/knowledge_graph/ai_capex_cash_conversion.md','knowledge_edge','edge_id')
        edge=edges['KG-ACC-C04']
        self.assertEqual((edge['as_of'],edge['review_due']),('2026-12-09','2026-12-16'))
        self.assertEqual(edge['materiality'],'adjacent')
        self.assertIn('#C44',edge['claim_refs'])
        self.assertEqual(edges['KG-ACC-C01']['as_of'],'2026-10-29')
        meta=records(CAPEX,'research_topic')[0]
        self.assertEqual((meta['last_reviewed_at'],meta['review_due']),('2026-08-01','2026-08-15'))

    def test_frozen_candidates_not_forced_to_promote(self):
        candidates=records(RADAR,'research_candidate')
        self.assertEqual([(c['rank'],c['status']) for c in candidates],[('1','watch'),('2','watch'),('3','watch')])
        # Scheduling is mutable; historical observations and the earliest recorded due dates are not.
        text=(ROOT/RADAR).read_text(encoding='utf8')
        history=text.split('## 12月12日',1)[1].split('## 12月14日',1)[0]
        self.assertIn('下一節點依序為12/16、12/21、12/23',history)
        for candidate,original_due in zip(candidates,('2026-12-16','2026-12-21','2026-12-23')):
            with self.subTest(candidate=candidate['candidate_id']):
                self.assertGreaterEqual(candidate['next_check'],original_due)

    def test_scan_does_not_call_missing_dates_zero_announcements(self):
        with (ROOT/'notes/research_topics/scan_log.csv').open(encoding='utf8',newline='') as stream:
            scan=next(r for r in csv.DictReader(stream) if r['scan_id']=='scan-2026-12-12-filing-and-evidence-branches')
        self.assertEqual(scan['scope'],'partial')
        for marker in ('只觀測12/11','缺12/10與12/12','121配對只作索引','保留原11/25到期'):
            self.assertIn(marker,scan['coverage_note'])

    def test_snapshot_preserves_monthly_record_without_support_rate(self):
        now=json.loads((ROOT/'notes/research_method_reviews/2026-12-12_01.json').read_text(encoding='utf8'))
        prior=json.loads((ROOT/'notes/research_method_reviews/2026-12-09_01.json').read_text(encoding='utf8'))
        self.assertEqual(now['corrections']['monitorReviewEvents']-prior['corrections']['monitorReviewEvents'],15)
        self.assertEqual(now['monitors']['dueOrOverdue'],3)
        self.assertEqual(now['claims']['active']-prior['claims']['active'],8)
        self.assertEqual(now['sources']['active']-prior['sources']['active'],4)
        self.assertEqual(now['monitors']['active'],prior['monitors']['active'])
        self.assertFalse(now['calibration']['descriptiveBreakdownReady'])

    def test_ercot_notice_is_not_pdf_statistics_or_project_acceptance(self):
        path='notes/research_topics/2026-08-01_800vdc_execution_readiness.md'
        sources=keyed(path,'research_source','source_id')
        claims=keyed(path,'research_claim','claim_id')
        self.assertIn('沒有原HTML或報告PDF位元組SHA',sources['S27']['limitation'])
        self.assertEqual(claims['C32']['as_of'],'2026-12-10')
        self.assertEqual(claims['C33']['as_of'],'2026-10-30')
        self.assertIn('11月第二批當時仍預計',claims['C33']['claim'])
        self.assertIn('不命中T5',claims['C33']['boundary'])
        edges=keyed('notes/knowledge_graph/800vdc_execution_readiness.md','knowledge_edge','edge_id')
        self.assertEqual(edges['KG-8ER-I21']['as_of'],'2026-12-10')
        self.assertEqual(edges['KG-8ER-C02']['as_of'],'2026-07-14')

    def test_new_specification_has_same_source_group_and_no_and_closure(self):
        path='notes/research_topics/2026-08-09_ai_storage_data_plane.md'
        sources=keyed(path,'research_source','source_id')
        claims=keyed(path,'research_claim','claim_id')
        self.assertEqual(sources['S29']['independence_group'],sources['S22']['independence_group'])
        self.assertIn('2026-09-25',sources['S29']['limitation'])
        self.assertIn('physical bytes written',claims['C35']['claim'])
        self.assertIn('原T4 AND條件仍未閉合',claims['C36']['basis'])
        row=next(r for r in self.rows() if r['topic_id']=='MI-2026-08-09-AI-STORAGE-DATA-PLANE')
        self.assertEqual(row['result'],'not_yet_testable')
        edges=keyed('notes/knowledge_graph/ai_storage_data_plane.md','knowledge_edge','edge_id')
        self.assertEqual(edges['KG-ASD-I16']['as_of'],'2026-08-14')


if __name__=='__main__':
    unittest.main()
