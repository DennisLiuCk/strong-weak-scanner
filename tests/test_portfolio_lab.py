"""Registration isolation, fixed look provenance and independent accounting."""
import copy
from decimal import localcontext
import gzip
import json
from pathlib import Path
import sqlite3
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import audit_portfolio_lab as audit
import event_returns as er
import experiment_lab as ranks
import portfolio_engine as engine
import portfolio_lab as lab


def inputs(n=44):
    dates = [f'2026-{1 + i // 28:02d}-{1 + i % 28:02d}' for i in range(n)]
    signals = {d: {'ids': ['A', 'B'], 'regime': int(i % 7 < 3),
                   'receipt': {'source': 'fixture', 'captured_at': d}}
               for i, d in enumerate(dates)}
    prices = {(d, s): {'open': 100 + i + k, 'close': 101 + i + k}
              for i, d in enumerate(dates) for k, s in enumerate(('A', 'B'))}
    return dates, signals, prices


def report_fixture(n=44):
    dates, signals, prices = inputs(n)
    cfg = lab.load_config()
    bundle = (dates, {k: copy.deepcopy(signals) for k in lab.LABELS}, er.EventReturns(prices), {}, {})
    with mock.patch.object(lab, 'load_inputs', return_value=bundle):
        return lab.analyze(None, cfg, {'test': 'fingerprint'})


class PortfolioLabTests(unittest.TestCase):
    def loader_fixture(self):
        con = sqlite3.connect(':memory:')  # Isolated test fixture writer, never production analysis.
        con.row_factory = sqlite3.Row
        con.executescript('''
            CREATE TABLE market(date TEXT);
            CREATE TABLE universe(stock_id TEXT);
            CREATE TABLE market_daily(date TEXT, regime INTEGER);
            CREATE TABLE daily_scores(date TEXT, stock_id TEXT, tier TEXT);
            CREATE TABLE price(date TEXT,stock_id TEXT,open REAL,close REAL);
            CREATE TABLE dividend_result(date TEXT,stock_id TEXT,before_price REAL,reference_price REAL);
            CREATE TABLE split_event(date TEXT,stock_id TEXT,before_price REAL,after_price REAL);
            CREATE TABLE oos_signal_snapshots(snapshot_id TEXT,date TEXT,stock_id TEXT,tier TEXT);
            CREATE TABLE oos_market_snapshots(snapshot_id TEXT,data_date TEXT,market_date TEXT,regime INTEGER);
        ''')
        days = ['2026-11-10', '2026-11-11', '2026-11-12', '2026-11-13']
        runs = {}
        for sid in ('A', 'B'):
            con.execute('INSERT INTO universe VALUES(?)', (sid,))
        for i, day in enumerate(days):
            con.execute('INSERT INTO market VALUES(?)', (day,))
            con.execute('INSERT INTO market_daily VALUES(?,?)', (day, i % 2))
            for sid in ('A', 'B'):
                con.execute('INSERT INTO price VALUES(?,?,?,?)', (day, sid, 100, 101))
                con.execute('INSERT INTO daily_scores VALUES(?,?,?)', (day, sid, '真強'))
                con.execute('INSERT INTO oos_signal_snapshots VALUES(?,?,?,?)', ('run' + day, day, sid, '真強'))
            con.execute('INSERT INTO oos_market_snapshots VALUES(?,?,?,?)', ('run' + day, day, day, i % 2))
            runs[day] = {'snapshot_id': 'run' + day, 'data_date': day,
                         'captured_at': day + 'T15:50:00+00:00', 'stock_count': 2,
                         'score_hash': day, 'content_hash': day, 'universe_hash': 'fixture',
                         'groups_hash': 'fixture'}
        cfg = {**lab.load_config(), 'replay_warmup_days': 0, 'score_cutoff': '2026-10-09',
               'registered_at': '2026-11-10T08:00:00+08:00'}
        return con, cfg, days, runs

    def test_loader_uses_strict_registration_day_and_cutoff_without_backdating(self):
        con, cfg, days, runs = self.loader_fixture()
        try:
            with mock.patch.object(lab.evidence_status, 'current_score_runs', return_value=runs), \
                 mock.patch.object(lab.evidence_status, 'first_official_runs', return_value=runs):
                cal, sets, outcomes, _, rejected = lab.load_inputs(con, cfg, days[2])
            self.assertEqual(cal, days[:3])
            self.assertEqual(sorted(sets['forward']), days[1:3])
            self.assertEqual(sorted(sets['frozen_replay']), days[:3])
            self.assertNotIn((days[-1], 'A'), outcomes.prices)
            self.assertEqual(rejected, {})
        finally:
            con.close()

    def test_loader_rejects_incomplete_frozen_input_instead_of_using_revised_score(self):
        con, cfg, days, runs = self.loader_fixture()
        con.execute('DELETE FROM oos_signal_snapshots WHERE date=? AND stock_id=?', (days[1], 'A'))
        try:
            with mock.patch.object(lab.evidence_status, 'current_score_runs', return_value=runs), \
                 self.assertRaisesRegex(ValueError, 'incomplete frozen signal'):
                lab.load_inputs(con, cfg)
        finally:
            con.close()

    def test_loader_rejects_stale_frozen_market_regime(self):
        con, cfg, days, runs = self.loader_fixture()
        con.execute('UPDATE oos_market_snapshots SET market_date=? WHERE data_date=?', (days[0], days[1]))
        try:
            with mock.patch.object(lab.evidence_status, 'current_score_runs', return_value=runs), \
                 self.assertRaisesRegex(ValueError, 'incomplete frozen signal'):
                lab.load_inputs(con, cfg)
        finally:
            con.close()

    def test_loader_keeps_rejected_first_official_gap_visible(self):
        con, cfg, days, runs = self.loader_fixture()
        eligible = {d: r for d, r in runs.items() if d != days[1]}
        try:
            with mock.patch.object(lab.evidence_status, 'current_score_runs', return_value=eligible), \
                 mock.patch.object(lab.evidence_status, 'first_official_runs', return_value=runs):
                cal, sets, outcomes, exclusions, rejected = lab.load_inputs(con, cfg)
            self.assertEqual(rejected, {days[1]: 'late_or_incompatible_first_official'})
            with self.assertRaisesRegex(ValueError, 'missing prior-day signal'):
                engine.simulate(cal, sets['frozen_replay'], outcomes, exclusions, {d: 1 for d in eligible}, 0, 0)
        finally:
            con.close()

    def test_loader_refuses_missing_replay_population(self):
        con, cfg, days, runs = self.loader_fixture()
        con.execute('DELETE FROM daily_scores WHERE date=? AND stock_id=?', (days[1], 'A'))
        try:
            with self.assertRaisesRegex(ValueError, 'incomplete replay scores'):
                lab.load_inputs(con, cfg)
        finally:
            con.close()

    def test_separate_rank_and_portfolio_registrations(self):
        self.assertNotEqual(ranks.CONFIG_PATH, lab.CONFIG_PATH)
        with tempfile.TemporaryDirectory() as folder:
            rank = Path(folder) / 'rank.json'
            risk = Path(folder) / 'risk.json'
            rank.write_bytes(ranks.CONFIG_PATH.read_bytes())
            risk.write_bytes(lab.CONFIG_PATH.read_bytes())
            before = ranks.source_fingerprint(ranks.load_config(rank))
            settings = json.loads(risk.read_bytes())
            settings['portfolio_research']['buy_fee'] = .2
            risk.write_bytes(lab.canonical(settings))
            self.assertEqual(before, ranks.source_fingerprint(ranks.load_config(rank)))
            cfg = {**ranks.load_config(rank), 'protocol': 'rank-fixture'}
            receipt = ranks.register(cfg, rank, Path(folder) / 'registry')
            self.assertNotIn('portfolio_research', receipt['config'])
            self.assertEqual(ranks.load_config(rank), receipt['config'])
            self.assertEqual(json.loads(risk.read_bytes()), settings)

    def test_portfolio_fingerprint_does_not_include_ranking_config(self):
        source = json.loads(lab.CONFIG_PATH.read_text(encoding='utf-8'))
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'config.json'
            path.write_bytes(lab.canonical(source))
            before = lab.source_fingerprint(lab.load_config(path))
            source['cost_pp'] = ranks.load_config()['cost_pp'] + .1
            path.write_bytes(lab.canonical(source))
            self.assertEqual(before, lab.source_fingerprint(lab.load_config(path)))
            source['portfolio_research']['buy_fee'] += .001
            path.write_bytes(lab.canonical(source))
            self.assertNotEqual(before, lab.source_fingerprint(lab.load_config(path)))

    def test_risk_registration_is_now_append_only_and_preserves_ranks(self):
        source = json.loads(lab.CONFIG_PATH.read_text(encoding='utf-8'))
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'config.json'
            path.write_bytes(lab.canonical(source))
            prior = ranks.CONFIG_PATH.read_bytes()
            cfg = {**source['portfolio_research'], 'protocol': 'risk-fixture',
                   'registered_at': '2000-01-01T00:00:00+08:00'}
            receipt = lab.register(cfg, path, Path(folder) / 'registry')
            updated = json.loads(path.read_text(encoding='utf-8'))
            self.assertEqual(prior, ranks.CONFIG_PATH.read_bytes())
            self.assertEqual(updated['portfolio_research'], receipt['config'])
            self.assertNotEqual(receipt['registered_at'], cfg['registered_at'])
            self.assertEqual(lab.check_registration(receipt['config'], Path(folder) / 'registry'),
                             lab.source_fingerprint(receipt['config']))
            with self.assertRaisesRegex(ValueError, 'already registered'):
                lab.register(cfg, path, Path(folder) / 'registry')

    def test_fixed_looks_exclude_impossible_ex_post_controls(self):
        report = report_fixture()
        self.assertTrue(all(v['ready'] for v in report['forward_looks']))
        for look in report['forward_looks']:
            for case in look['cases'].values():
                self.assertTrue(all(not a.startswith('MATCH_') for a in case['summaries']))
                self.assertEqual(case['summaries']['FULL']['n_days'], look['n'])

    def test_first_n_ledgers_are_lf_append_only_and_future_invariant(self):
        report = report_fixture()
        with tempfile.TemporaryDirectory() as folder:
            lab.freeze_reviews(folder, report)
            files = sorted(Path(folder).rglob('*.json'))
            self.assertEqual(len(files), 3)
            original = {p: p.read_bytes() for p in files}
            self.assertTrue(all(b'\r' not in raw for raw in original.values()))
            # Appending newer days, prices/events and ex-post diagnostics may not
            # rewrite any of the first 40 actual forward records.
            for dataset in report['datasets'].values():
                for case in dataset['cases'].values():
                    for arm, path in case['paths'].items():
                        path[-1]['nav'] += .1
                        if arm.startswith('MATCH_'):
                            path[0]['nav'] += 10
            lab.freeze_reviews(folder, report)
            self.assertEqual(original, {p: p.read_bytes() for p in files})
            report['datasets']['forward']['cases']['0']['paths']['FULL'][0]['inputs']['quotes'][0]['open'] += 1
            with self.assertRaisesRegex(ValueError, 'history drift'):
                lab.freeze_reviews(folder, report)
            self.assertEqual(original, {p: p.read_bytes() for p in files})

    def test_missing_regime_fails_instead_of_using_later_flag(self):
        dates, signals, prices = inputs(5)
        signals[dates[1]].pop('regime')
        cfg = lab.load_config()
        bundle = dates, {k: signals for k in lab.LABELS}, er.EventReturns(prices), {}, {}
        with mock.patch.object(lab, 'load_inputs', return_value=bundle):
            with self.assertRaises(KeyError):
                lab.analyze(None, cfg, {})

    def test_future_data_cannot_drift_first_n_real_paths(self):
        dates, signals, prices = inputs(25)
        early = engine.simulate(dates[:12], {d: v for d, v in signals.items() if d <= dates[11]},
                                er.EventReturns(prices), {}, {d: .5 for d in signals}, .001425, .004425)
        prices[dates[-1], 'A']['close'] = 900
        late = engine.simulate(dates, signals, er.EventReturns(prices, [('A', dates[-1], 'dividend', 200, 190)]),
                               {}, {d: .5 for d in signals}, .001425, .004425)
        self.assertEqual(early, late[:len(early)])

    def test_decimal_affine_audit_disagrees_with_tampered_report(self):
        dates, signals, prices = inputs(12)
        cfg = lab.load_config()
        report = report_fixture(12)
        bundle = dates, {k: signals for k in lab.LABELS}, er.EventReturns(prices), {}, {}
        decimal_prices = {key: {k: audit.D(v) for k, v in p.items()} for key, p in prices.items()}
        with mock.patch.object(lab, 'load_inputs', return_value=bundle), \
             mock.patch.object(audit, 'decimal_prices', return_value=(decimal_prices, {})), localcontext() as ctx:
            ctx.prec = 60
            self.assertTrue(audit.audit(report, None)['passed'])
            report['datasets']['replay']['cases']['0']['paths']['FULL'][0]['nav'] += .01
            self.assertFalse(audit.audit(report, None)['passed'])

    def test_hac_summary_uses_actual_calendar_distance_for_gapped_buckets(self):
        cfg = lab.load_config()
        dates = list(range(50))
        used = list(range(0, 50, 2))
        values = [i % 5 - 2 for i in used]
        summary = lab.summarize(values, used, dates, cfg)
        for lag in cfg['hac_lags']:
            independent = audit.quadratic_summary(values, used, dates, lag)
            for field in ('mean', 'se', 'eff_obs', 'episodes'):
                if independent[field] is None:
                    self.assertIsNone(summary[str(lag)][field])
                else:
                    self.assertAlmostEqual(summary[str(lag)][field], independent[field])

    def test_ex_post_target_match_is_average_used_signal_not_unused_last_day(self):
        report = report_fixture(9)
        case = report['datasets']['replay']['cases']['0']
        target = sum(r['target_exposure'] for r in case['paths']['REGIME_HALF']) / 8
        self.assertTrue(all(abs(r['target_exposure'] - target) < 1e-14
                            for r in case['paths']['MATCH_REGIME_HALF']))

    def test_output_cannot_overwrite_database_or_inputs(self):
        for target in ('data', 'scripts/x', 'config/x', 'archive/x', '.'):
            with self.assertRaises(ValueError):
                lab.validate_output_paths(lab.ROOT / 'data/findmind.db', lab.ROOT / target, lab.ROOT / 'reports')
        lab.validate_output_paths(lab.ROOT / 'data/findmind.db', lab.ROOT / 'tmp/safe', lab.ROOT / 'reports')

    def test_all_arms_costs_and_lag_sensitivities_remain_visible(self):
        report = report_fixture(10)
        compact = lab.compact_report(report)
        self.assertEqual(set(compact['datasets']), set(lab.LABELS))
        for data in compact['datasets'].values():
            self.assertEqual(set(data['cases']), {'0', '10'})
            for case in data['cases'].values():
                self.assertEqual(len(case['summaries']), 7)
                self.assertNotIn('paths', case)
                self.assertEqual(set(case['summaries']['FULL']['daily']), {'4', '10', '20'})


if __name__ == '__main__':
    unittest.main()
