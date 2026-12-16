"""Partial evidence advances only its own branch; unfinished work retains its deadline."""
import csv
import hashlib
import json
import unittest
from collections import Counter
from test_research_cycle_20261012 import ROOT, records
from test_research_cycle_20261019 import keyed

PRIORITY='notes/research_topics/2026-07-29_priority_q2_disclosures.md'
HUT='notes/research_topics/2026-09-10_dc_phase_delivery.md'
TRUST='notes/research_topics/2026-08-08_ai_rack_trust_root.md'
ASE='notes/research_topics/2026-08-02_ai_process_control_intensity.md'
AMD='notes/research_topics/2026-08-02_amd_helios_deployment_ladder.md'
UNPERFORMED={
    'MI-2026-07-30-YAGEO-Q2-EARNINGS-CALL#T5',
    'MI-2026-07-31-MISSED-PRIORITY-Q2#T11',
}


class ResearchCycleDecember14Test(unittest.TestCase):
    def rows(self):
        with (ROOT/'notes/research_method_reviews/monitor_reviews.csv').open(encoding='utf8',newline='') as stream:
            return [r for r in csv.DictReader(stream) if r['checked_at']=='2026-12-14']

    def test_due_cohort_and_unperformed_work_are_not_relabelled(self):
        rows=self.rows()
        pairs={r['topic_id']+'#'+r['monitor_id'] for r in rows}
        self.assertEqual((len(rows),len(pairs)),(21,21))
        self.assertFalse(pairs&UNPERFORMED)
        self.assertEqual(Counter(r['result'] for r in rows),
                         {'not_yet_testable':18,'no_new_evidence':1,'new_support':2})
        self.assertEqual(hashlib.sha256('\n'.join(sorted(pairs|UNPERFORMED)).encode()).hexdigest(),
                         '34abfb1b5fbefe88eea123416e4d13124c90316061c4ef02fa41f16451d1a72f')
        self.assertTrue(all('原有效期限2026-' in r['notes'] for r in rows))

    def test_partial_formal_or_support_keeps_remaining_backlog(self):
        row=next(r for r in self.rows() if r['topic_id']=='MI-2026-07-29-PRIORITY-Q2-DISCLOSURES')
        self.assertEqual((row['monitor_id'],row['result'],row['evidence_source_ids']),('T9','new_support','S37'))
        self.assertIn('Q3',row['notes'])
        self.assertIn('不是Q2追溯簽核',row['notes'])
        monitors=keyed(PRIORITY,'monitoring_item','monitor_id')
        self.assertEqual(monitors['T9']['next_check'],'2026-08-19')
        self.assertIn('任一公司',monitors['T9']['trigger'])
        self.assertEqual(monitors['T12']['next_check'],'2026-11-25')
        self.assertIn('12/14建立',monitors['T12']['frequency_detail'])
        self.assertIn('3675',monitors['T12']['metric'])

    def test_formal_note_and_manifest_share_verified_scope(self):
        from qual_notes import content_digest
        path='notes/qualitative/6271_同欣電.md'
        note=records(path,'meta')[0]
        self.assertEqual(note['verification_status'],'independently_verified')
        self.assertEqual(note['latest_financial_period'],'2026Q3')
        self.assertEqual(note['review_method'],'offline_evidence_pack_independent_recalculation')
        self.assertNotEqual(note['drafted_by'],note['reviewed_by'])
        self.assertEqual(note['reviewed_content_sha256'],content_digest((ROOT/path).read_text(encoding='utf8')))
        manifest=json.loads((ROOT/note['evidence_pack_manifest']).read_text(encoding='utf8'))
        self.assertEqual(manifest['pack_sha256'],note['evidence_pack_sha256'])
        self.assertEqual(len(manifest['documents']),4)
        self.assertEqual({role for doc in manifest['documents'] for role in doc['roles']},
                         {'annual_report','annual_financials','latest_quarterly_report','latest_investor_conference'})
        self.assertNotIn(88,manifest['documents'][0]['cited_pages'])
        body=(ROOT/path).read_text(encoding='utf8')
        self.assertNotIn('則包含實體基板製造',body)
        self.assertIn('714,243',body)
        self.assertIn('並非公司定義的自由現金流',body)
        hypotheses='notes/leading_hypotheses/6271_同欣電.md'
        anchor=records(hypotheses,'meta')[0]
        self.assertEqual(anchor['formal_note_content_sha256'],note['reviewed_content_sha256'])
        self.assertEqual(anchor['next_review'],'2026-08-31')
        self.assertEqual(anchor['content_as_of'],'2026-07-12')
        self.assertEqual([(h['lifecycle'],h['review_due']) for h in records(hypotheses,'hypothesis_meta')],
                         [('open','2026-08-31'),('open','2026-08-31')])
        self.assertEqual(len(records(hypotheses,'transition')),2)
        self.assertIn('不是目前市場狀態',(ROOT/hypotheses).read_text(encoding='utf8'))

    def test_removal_obligations_do_not_complete_ai_rent_monitor(self):
        claims=keyed(HUT,'research_claim','claim_id')
        self.assertIn('全部服務子公司',claims['C16']['claim'])
        self.assertIn('不是已通知約200 MW專屬成本',claims['C16']['boundary'])
        self.assertIn('35.4-28.2=7.2',claims['C17']['basis'])
        self.assertIn('尚未安排或承諾',claims['C19']['claim'])
        row=next(r for r in self.rows() if r['topic_id']=='MI-2026-09-10-DC-PHASE-DELIVERY')
        self.assertEqual(row['result'],'not_yet_testable')
        sources=keyed(HUT,'research_source','source_id')
        self.assertEqual(sources['S13']['published_at'],'2026-12-01')
        self.assertEqual(sources['S14']['accepted_at'],'2026-12-14')
        self.assertEqual(sources['S13']['independence_group'],sources['S14']['independence_group'])
        edges=keyed('notes/knowledge_graph/dc_phase_delivery.md','knowledge_edge','edge_id')
        self.assertEqual(edges['KG-DCP-C01']['as_of'],'2026-11-04')
        self.assertEqual(edges['KG-DCP-C02']['review_due'],'2026-12-14')
        self.assertEqual(edges['KG-DCP-C03']['commercial_stage'],'planned')

    def test_oem_or_branch_and_spec_conflict_remain_separate(self):
        source=keyed(TRUST,'research_source','source_id')['S19']
        self.assertEqual(source['published_at'],'2026-12-08')
        self.assertIn('核心規格',source['limitation'])
        self.assertIn('12/12',source['limitation'])
        row=next(r for r in self.rows() if r['topic_id']=='MI-2026-08-08-AI-RACK-TRUST-ROOT')
        self.assertEqual((row['result'],row['claim_action']),('new_support','new_claim'))
        edge=keyed('notes/knowledge_graph/ai_rack_trust_root.md','knowledge_edge','edge_id')['KG-TRT-C01']
        self.assertEqual((edge['commercial_stage'],edge['as_of']),('capability','2026-08-08'))
        self.assertNotIn('目前仍缺買方採用與財務證據',(ROOT/TRUST).read_text(encoding='utf8'))

    def test_old_company_stage_statement_is_not_branded_delivery(self):
        source=keyed(AMD,'research_source','source_id')['S38']
        self.assertEqual((source['published_at'],source['accepted_at'],source['independence_group']),
                         ('2026-10-23','2026-12-14','aic'))
        claim=keyed(AMD,'research_claim','claim_id')['C42']
        self.assertIn('T5量產AND財務',claim['boundary'])
        rows=[r for r in self.rows() if r['topic_id']=='MI-2026-08-02-AMD-HELIOS-DEPLOYMENT-LADDER' and r['monitor_id'] in ('T5','T12')]
        self.assertTrue(all(r['result']=='not_yet_testable' for r in rows))

    def test_failure_localization_is_not_yield_or_external_tool_sales(self):
        claims=keyed(ASE,'research_claim','claim_id')
        self.assertIn('N、分布',claims['C48']['boundary'])
        self.assertIn('根因判定',claims['C49']['claim'])
        edges=keyed('notes/knowledge_graph/process_control_measurement_contract.md','knowledge_edge','edge_id')
        edge=edges['KG-PCMC-C04']
        self.assertEqual((edge['commercial_stage'],edge['materiality'],edge['exclusivity']),
                         ('deployment','named_product','unknown'))
        self.assertIn('非對外工具銷售',edge['boundary'])
        self.assertEqual(edges['KG-PCMC-C01']['as_of'],'2026-08-12')
        self.assertEqual(edges['KG-PCMC-I22']['evidence_state'],'inference')

    def test_candidate_ranks_and_partial_scan_are_preserved(self):
        candidates=records('notes/research_candidates/2026-09-13_verification_gaps.md','research_candidate')
        self.assertEqual([(c['rank'],c['status']) for c in candidates],[('1','watch'),('2','watch'),('3','watch')])
        # Current scheduling can advance after a documented later review; the
        # historical December 14 scan remains append-only below.
        self.assertTrue(all(c['next_check']>=old for c,old in zip(
            candidates,['2026-12-16','2026-12-21','2026-12-23'])))
        with (ROOT/'notes/research_topics/scan_log.csv').open(encoding='utf8',newline='') as stream:
            scan=next(r for r in csv.DictReader(stream) if r['scan_id']=='scan-2026-12-14-partial-evidence-and-signoff')
        self.assertEqual(scan['scope'],'partial')
        self.assertIn('只觀測12/13',scan['coverage_note'])
        self.assertIn('缺12/14',scan['coverage_note'])

    def test_snapshot_records_changes_without_support_rate(self):
        before=json.loads((ROOT/'notes/research_method_reviews/2026-12-12_01.json').read_text(encoding='utf8'))
        now=json.loads((ROOT/'notes/research_method_reviews/2026-12-14_01.json').read_text(encoding='utf8'))
        self.assertEqual(now['corrections']['monitorReviewEvents']-before['corrections']['monitorReviewEvents'],21)
        self.assertEqual(now['claims']['active']-before['claims']['active'],9)
        self.assertEqual(now['sources']['active']-before['sources']['active'],6)
        self.assertEqual(now['monitors']['active']-before['monitors']['active'],1)
        self.assertEqual(now['monitors']['dueOrOverdue'],3)
        self.assertFalse(now['calibration']['descriptiveBreakdownReady'])


if __name__=='__main__':
    unittest.main()
