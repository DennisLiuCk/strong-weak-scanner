"""A completed review can retain a source conflict; partial checks stay due."""
import csv
import hashlib
import json
import unittest
from collections import Counter
from test_research_cycle_20261012 import ROOT, records
from test_research_cycle_20261019 import keyed

PRIORITY = 'notes/research_topics/2026-07-29_priority_q2_disclosures.md'
UNPERFORMED = {
    'MI-2026-07-30-YAGEO-Q2-EARNINGS-CALL#T5',
    'MI-2026-07-31-MISSED-PRIORITY-Q2#T11',
    'MI-2026-08-01-US-ADVANCED-PACKAGING-REGIONALIZATION#T8',
    'MI-2026-08-02-LIQUID-COOLING-QUALIFICATION-LADDER#T8',
    'MI-2026-08-03-LIQUID-COOLING-LOOP-BOUNDARIES#T2',
    'MI-2026-08-07-AI-RACK-ACTION-CONTRACT#T3',
}

class ResearchCycleDecember16Test(unittest.TestCase):
    def rows(self):
        with (ROOT/'notes/research_method_reviews/monitor_reviews.csv').open(encoding='utf8', newline='') as stream:
            return [r for r in csv.DictReader(stream) if r['checked_at']=='2026-12-16']

    def test_frozen_cohort_and_unperformed_work(self):
        rows=self.rows()
        pairs={r['topic_id']+'#'+r['monitor_id'] for r in rows}
        self.assertEqual((len(rows),len(pairs)),(48,48))
        self.assertFalse(pairs & UNPERFORMED)
        self.assertEqual(Counter(r['result'] for r in rows),
                         {'not_yet_testable':41,'no_new_evidence':6,'new_support':1})
        self.assertEqual(hashlib.sha256('\n'.join(sorted(pairs|UNPERFORMED)).encode()).hexdigest(),
                         'e4d440dd46ef999e871396f5e5eaf7691c1775313ebdd05c70ef5816d751b14f')
        self.assertTrue(all('原有效期限2026-' in r['notes'] for r in rows))
        self.assertTrue(all(r['claim_action']=='none' and not r['evidence_source_ids']
                            for r in rows if r['result']!='new_support'))

    def test_work_signoff_does_not_resolve_source_conflict(self):
        row=next(r for r in self.rows() if r['result']=='new_support')
        self.assertEqual((row['topic_id'],row['monitor_id'],row['evidence_source_ids']),
                         ('MI-2026-07-29-PRIORITY-Q2-DISCLOSURES','T12','S38'))
        self.assertIn('conflicted/source_internal',row['notes'])
        monitors=keyed(PRIORITY,'monitoring_item','monitor_id')
        self.assertEqual(monitors['T12']['next_check'],'2026-11-25')
        self.assertIn('不同reviewer離線重算簽核',monitors['T12']['trigger'])
        self.assertEqual(monitors['T13']['next_check'],'2026-12-23')
        self.assertIn('908022',monitors['T13']['trigger'])
        claims=keyed(PRIORITY,'research_claim','claim_id')
        self.assertIn('不是independently_verified',claims['C37']['claim'])
        self.assertIn('200千元',claims['C38']['claim'])
        self.assertIn('不推舞弊',claims['C38']['boundary'])

    def test_formal_pack_digest_pages_and_conflict_hold(self):
        from qual_notes import content_digest
        path='notes/qualitative/3675_德微.md'
        note=records(path,'meta')[0]
        self.assertEqual(note['verification_status'],'conflicted')
        self.assertEqual(note['conflict_kind'],'source_internal')
        self.assertEqual(note['conflict_pages'],'S2:5,25')
        self.assertEqual(note['latest_financial_period'],'2026Q3')
        self.assertEqual(note['review_method'],'offline_evidence_pack_independent_recalculation')
        self.assertNotEqual(note['drafted_by'],note['reviewed_by'])
        self.assertEqual(note['reviewed_content_sha256'],content_digest((ROOT/path).read_text(encoding='utf8')))
        manifest=json.loads((ROOT/note['evidence_pack_manifest']).read_text(encoding='utf8'))
        self.assertEqual(manifest['pack_sha256'],note['evidence_pack_sha256'])
        self.assertEqual(len(manifest['documents']),4)
        self.assertEqual(sum(len(d['cited_pages']) for d in manifest['documents']),30)
        self.assertTrue({5,25} <= set(next(d for d in manifest['documents'] if d['id']=='S2')['cited_pages']))

    def test_old_hypotheses_expire_without_backdating(self):
        path='notes/leading_hypotheses/3675_德微.md'
        meta=records(path,'meta')[0]
        self.assertEqual((meta['status'],meta['content_as_of'],meta['next_review']),
                         ('closed','2026-07-12','none'))
        self.assertEqual(meta['conflict_detected_at'],'2026-12-16')
        self.assertEqual(meta['formal_note_content_sha256'],
                         records('notes/qualitative/3675_德微.md','meta')[0]['reviewed_content_sha256'])
        self.assertEqual([(h['lifecycle'],h['review_due']) for h in records(path,'hypothesis_meta')],
                         [('expired_unresolved','none'),('expired_unresolved','none')])
        transitions=records(path,'transition')
        self.assertEqual(len(transitions),4)
        self.assertIn('不是目前市場狀態',(ROOT/path).read_text(encoding='utf8'))

    def test_scientific_opinion_is_not_sector_law(self):
        path='notes/research_topics/2026-08-12_semiconductor_pfas_exposure.md'
        sources=keyed(path,'research_source','source_id')
        self.assertEqual(sources['S28']['independence_group'],sources['S29']['independence_group'])
        row=next(r for r in self.rows() if r['topic_id']=='MI-2026-08-12-SEMICONDUCTOR-PFAS-EXPOSURE')
        self.assertEqual(row['result'],'not_yet_testable')
        self.assertIn('AND仍未齊',row['notes'])
        edge=keyed('notes/knowledge_graph/semiconductor_pfas_exposure.md','knowledge_edge','edge_id')['KG-PFAS-I01']
        self.assertEqual((edge['as_of'],edge['review_due']),('2026-12-14','2026-12-21'))

    def test_text_only_report_is_not_raw_or_energization(self):
        row=next(r for r in self.rows() if r['topic_id']=='MI-2026-08-01-800VDC-EXECUTION-READINESS' and r['monitor_id']=='T4')
        self.assertEqual(row['result'],'not_yet_testable')
        source=keyed('notes/research_topics/2026-08-01_800vdc_execution_readiness.md','research_source','source_id')['S29']
        self.assertIn('403',source['limitation'])
        self.assertIn('未',source['limitation'])
        edge=keyed('notes/knowledge_graph/800vdc_execution_readiness.md','knowledge_edge','edge_id')['KG-8ER-I21']
        self.assertEqual((edge['as_of'],edge['review_due']),('2026-12-10','2026-12-18'))

    def test_recipe_and_work_in_progress_do_not_upgrade_old_edges(self):
        path='notes/research_topics/2026-07-21_nvidia_vera_rubin_production.md'
        claims=keyed(path,'research_claim','claim_id')
        self.assertIn('排除validation',claims['C36']['claim'])
        self.assertIn('實際run',claims['C37']['boundary'])
        self.assertEqual(keyed(path,'monitoring_item','monitor_id')['T8']['next_check'],'2026-12-23')
        glass=keyed('notes/knowledge_graph/glass_substrate_commercialization.md','knowledge_edge','edge_id')['KG-GLS-C01']
        self.assertEqual((glass['commercial_stage'],glass['as_of'],glass['review_due']),
                         ('validation','2026-07-27','2026-08-19'))
        self.assertIn('#C18',glass['claim_refs'])
        hybrid=keyed('notes/knowledge_graph/hybrid_bonding.md','knowledge_edge','edge_id')['KG-HYB-I01']
        self.assertEqual((hybrid['commercial_stage'],hybrid['as_of']),('capability','2026-03-02'))
        self.assertIn('short-loop',hybrid['boundary'])
        self.assertIn('不是完整產品',hybrid['boundary'])

    def test_partial_announcement_scan_and_candidate_order(self):
        with (ROOT/'notes/research_topics/scan_log.csv').open(encoding='utf8',newline='') as stream:
            row=next(r for r in csv.DictReader(stream) if r['scan_id']=='scan-2026-12-16-status-and-source-conflict')
        self.assertEqual(row['scope'],'partial')
        self.assertIn('15列9家',row['coverage_note'])
        self.assertIn('均缺12/16',row['coverage_note'])
        self.assertIn('擬購非交割',row['coverage_note'])
        candidates=records('notes/research_candidates/2026-09-13_verification_gaps.md','research_candidate')
        self.assertEqual([(c['rank'],c['status']) for c in candidates],[('1','watch'),('2','watch'),('3','watch')])
        self.assertTrue(all(c['next_check']>=date for c,date in zip(candidates,
                         ['2026-12-30','2026-12-21','2026-12-23'])))

    def test_two_append_only_snapshots_are_one_cycle_not_support_rate(self):
        load=lambda date: json.loads((ROOT/f'notes/research_method_reviews/{date}.json').read_text(encoding='utf8'))
        before,mid,now=map(load,['2026-12-14_01','2026-12-16_01','2026-12-16_02'])
        self.assertEqual(now['corrections']['monitorReviewEvents']-before['corrections']['monitorReviewEvents'],48)
        self.assertEqual(now['corrections']['monitorReviewEvents']-mid['corrections']['monitorReviewEvents'],1)
        self.assertEqual(now['claims']['active']-before['claims']['active'],10)
        self.assertEqual(now['sources']['active']-before['sources']['active'],10)
        self.assertEqual(now['monitors']['active']-before['monitors']['active'],2)
        self.assertEqual(now['graphs']['activeEdges']-before['graphs']['activeEdges'],1)
        self.assertEqual((now['monitors']['dueOrOverdue'],now['freshness']['staleTopics']),(6,42))
        self.assertFalse(now['calibration']['descriptiveBreakdownReady'])

if __name__=='__main__':
    unittest.main()
