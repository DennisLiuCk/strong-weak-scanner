"""成熟交易日不能冒充獨立觀測，首次空快照也不能被修正版掩蓋。"""
import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import evidence_status as es
import build_dashboard as bd
import json
import shutil
import subprocess


class EvidenceStatusTest(unittest.TestCase):
    def test_first_late_publication_cannot_be_replaced_by_later_eligible_revision(self):
        con = sqlite3.connect(":memory:")
        con.row_factory = sqlite3.Row
        self.addCleanup(con.close)
        con.execute("CREATE TABLE oos_snapshot_runs(data_date,captured_at,snapshot_id,is_official,quality_json)")
        con.executemany("INSERT INTO oos_snapshot_runs VALUES(?,?,?,?,?)", [
            ("2026-10-07", "01", "first", 1, json.dumps({"oos_eligible": False})),
            ("2026-10-07", "02", "revision", 1, json.dumps({"oos_eligible": True})),
            ("2026-10-06", "01", "legacy", 1, "{}"),
        ])
        self.assertEqual(set(es.first_official_runs(con, eligible_only=True)), {"2026-10-06"})

    def test_28_days_do_not_pass_and_disjoint_spans_are_counted(self):
        spine = [f"2026-{i:04d}" for i in range(60)]
        snap = spine[2:12] + spine[16:24] + spine[28:38]
        result = es.maturity(snap + snap, spine, spine[0], 10)
        self.assertEqual((result["oos_days"], result["oos_mature"]), (28, 28))
        self.assertEqual((result["eff_obs"], result["episodes"]), (2.8, 3))
        self.assertTrue(result["se_blocked"])

    def test_minimum_sample_only_allows_per_metric_review(self):
        spine = list(range(45))
        result = es.maturity(spine, spine, -1, 10)
        self.assertEqual(result["oos_mature"], 35)
        self.assertEqual(result["status"], "per_metric_review_required")
        self.assertIn("尚非策略通過", result["label"])
        self.assertFalse(result["se_blocked"])

    def test_nontrading_dates_and_cutoff_are_excluded(self):
        result = es.maturity([1, 2, 4, 8], [1, 2, 3, 4, 5, 6], 1, 2)
        self.assertEqual((result["oos_days"], result["oos_mature"]), (2, 2))
        self.assertEqual(es.maturity([], [], "2026-01-01", 10)["episodes"], 0)
        with self.assertRaises(ValueError):
            es.maturity([], [], None, 0)

    def test_home_uses_first_nonempty_publication_and_asof_report(self):
        # Fixture writes only to an isolated in-memory DB.
        con = sqlite3.connect(":memory:")
        con.row_factory = sqlite3.Row
        self.addCleanup(con.close)
        con.executescript("""
            CREATE TABLE daily_scores(date TEXT);
            CREATE TABLE daily_metrics(date TEXT);
            CREATE TABLE oos_snapshot_runs(data_date TEXT, captured_at TEXT,
                snapshot_id TEXT, is_official INTEGER);
            CREATE TABLE oos_signal_snapshots(snapshot_id TEXT);
            INSERT INTO oos_snapshot_runs VALUES
              ('2026-08-01','01','empty',1), ('2026-08-01','02','later',1),
              ('2026-08-02','01','valid',1), ('2026-08-03','01','local',0);
            INSERT INTO oos_signal_snapshots VALUES ('later'),('valid'),('local');
        """)
        days = [(f"2026-08-{d:02d}",) for d in range(1, 21)]
        con.executemany("INSERT INTO daily_metrics VALUES (?)", days)
        con.executemany("INSERT INTO daily_scores VALUES (?)", days)
        with tempfile.TemporaryDirectory() as folder:
            reports = Path(folder, "reports")
            reports.mkdir()
            for name in ["validate_2026-08-14.md", "validate_2026-08-21.md", "validate_z.md"]:
                (reports / name).write_text("title\n## ② Tier\n", encoding="utf-8")
            with patch.object(bd, "ROOT", folder):
                result = bd.build_strategy_status(con, "2026-08-20")
        # Legacy snapshots are preserved but cannot count toward a new score spec.
        self.assertEqual(result["oos_days"], 0)
        self.assertEqual(result["evidence"]["oos_mature"], 0)
        self.assertEqual(result["report_date"], "2026-08-14")
        self.assertTrue(result["report_tier_url"].endswith("validate_2026-08-14.md#L2"))

    def test_current_score_requires_exact_first_eligible_spec_after_cutoff(self):
        import score
        con = sqlite3.connect(":memory:")
        con.row_factory = sqlite3.Row
        self.addCleanup(con.close)
        con.execute("CREATE TABLE oos_snapshot_runs(data_date,captured_at,snapshot_id,is_official,quality_json)")
        quality = json.dumps({"score_spec_sha": score.score_spec_digest(), "oos_eligible": True})
        con.executemany("INSERT INTO oos_snapshot_runs VALUES(?,?,?,?,?)", [
            ("2026-10-09", "01", "cutoff", 1, quality),
            ("2026-10-12", "01", "wrong", 1, '{}'),
            ("2026-10-12", "02", "corrected", 1, quality),
            ("2026-10-13", "01", "ok", 1, quality),
            ("2026-10-14", "01", "late", 1, json.dumps({"score_spec_sha": score.score_spec_digest(), "oos_eligible": False})),
            ("2026-10-14", "02", "late_revision", 1, quality),
        ])
        self.assertEqual(set(es.current_score_runs(con, "2026-10-09")), {"2026-10-13"})

    def test_home_separates_existing_signal_clock_from_current_method_clock(self):
        import score
        con=sqlite3.connect(':memory:')
        con.row_factory=sqlite3.Row
        self.addCleanup(con.close)
        con.executescript('''CREATE TABLE daily_scores(date TEXT);
            CREATE TABLE daily_metrics(date TEXT);
            CREATE TABLE oos_snapshot_runs(data_date,captured_at,snapshot_id,is_official,quality_json);
            CREATE TABLE oos_signal_snapshots(snapshot_id);''')
        days=['2026-10-12','2026-10-13','2026-11-06']
        for d in days:
            con.execute('INSERT INTO daily_scores VALUES (?)',(d,))
            con.execute('INSERT INTO daily_metrics VALUES (?)',(d,))
            con.execute('INSERT INTO oos_snapshot_runs VALUES (?,?,?,?,?)',
                        (d,'01',d,1,json.dumps({'score_spec_sha':score.score_spec_digest(),'oos_eligible':True})))
            con.execute('INSERT INTO oos_signal_snapshots VALUES (?)',(d,))
        result=bd.build_strategy_status(con,days[-1])
        self.assertEqual(result['signal_evidence']['oos_days'],3)
        self.assertEqual(result['evidence']['oos_days'],0)
        self.assertEqual(result['evaluation_start_after'],'2026-11-07')

    @unittest.skipUnless(shutil.which('node'), 'node not on PATH')
    def test_rendered_status_keeps_signal_history_distinct_and_does_not_claim_independence(self):
        source=(Path(__file__).resolve().parents[1]/'scripts/dashboard_template.html').read_text(encoding='utf-8')
        function=source[source.index('function buildStrategyStatus()'):source.index('/* 兩視角分歧')]
        payload={'is_start':'2026-03-02','is_cutoff':'2026-10-09','evaluation_start_after':'2026-11-07',
                 'signal_evidence':{'oos_days':18},'evidence':es.maturity([],['2026-11-06'],'2026-11-07',10)}
        harness="""
function h(tag,attrs={},...children){return {tag,attrs,children,appendChild(node){this.children.push(node)}}}
function texts(node){if(!node||typeof node!=='object')return [];return [node.attrs.text||'',...node.children.flatMap(texts)]}
console.log(JSON.stringify(texts(buildStrategyStatus()).join(' ')));
"""
        result=subprocess.run([shutil.which('node'),'-e','const STRATEGY='+json.dumps(payload)+';\n'+function+harness],
                              capture_output=True,text=True,encoding='utf-8',timeout=15)
        self.assertEqual(result.returncode,0,result.stderr)
        rendered=json.loads(result.stdout)
        self.assertIn('首次正式快照 18 日',rendered)
        self.assertIn('方法登錄 2026-11-07 之後：快照 0 日',rendered)
        self.assertIn('啟發式尺度，非量得獨立觀測',rendered)
        self.assertNotIn('個有效獨立觀測',rendered)
