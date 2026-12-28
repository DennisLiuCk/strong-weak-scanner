"""Allocation accounting examples, attribution identities and immutable reviews."""
import copy
from decimal import localcontext
from pathlib import Path
import random
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import allocation_research as allocation
import audit_portfolio_lab as audit
import event_returns as er
import portfolio_engine as engine
import portfolio_lab as lab
from tests.test_portfolio_lab import inputs, report_fixture


class AllocationResearchTests(unittest.TestCase):
    def test_two_stock_half_update_preserves_budget_with_exact_known_weights(self):
        result = engine.rebalance({'A': .8, 'B': .2}, set(), {'A', 'B'}, {'A', 'B'}, 1, 0, 0, 0,
                                  allocation_fraction=.5)
        self.assertAlmostEqual(result['holdings']['A'], .65)
        self.assertAlmostEqual(result['holdings']['B'], .35)
        self.assertAlmostEqual(result['turnover'], .3)
        self.assertAlmostEqual(result['cash'], 0)

    def test_initial_or_all_new_selection_starts_equal_for_both_profiles(self):
        for fraction in (1, .5):
            initial = engine.rebalance({}, set(), {'A', 'B'}, {'A', 'B'}, .5, 0, 0, 1,
                                       allocation_fraction=fraction)
            self.assertEqual(initial['holdings'], {'A': .25, 'B': .25})
            self.assertEqual(initial['cash'], .5)
            rotated = engine.rebalance({'X': 1}, set(), {'A', 'B'}, {'A', 'B', 'X'}, 1, 0, 0, 0,
                                       allocation_fraction=fraction)
            self.assertEqual(rotated['holdings'], {'A': .5, 'B': .5})

    def test_removed_name_exits_and_new_name_is_positive_at_same_target_exposure(self):
        result = engine.rebalance({'A': .8, 'B': .2}, set(), {'A', 'C'}, {'A', 'B', 'C'}, 1, 0, 0, 0,
                                  allocation_fraction=.5)
        self.assertNotIn('B', result['holdings'])
        self.assertAlmostEqual(result['holdings']['A'], .75)
        self.assertAlmostEqual(result['holdings']['C'], .25)
        self.assertAlmostEqual(result['open_exposure'], 1)

    def test_half_and_cash_controls_keep_their_budgets_under_blending(self):
        for exposure in (0, .5, 1):
            result = engine.rebalance({'A': .8, 'B': .2}, set(), {'A', 'B'}, {'A', 'B'}, exposure,
                                      .001425, .004425, 0, allocation_fraction=.5)
            self.assertAlmostEqual(result['open_exposure'], exposure)
            self.assertGreaterEqual(result['cash'], 0)
            self.assertAlmostEqual(result['cash'] + sum(result['holdings'].values()) + result['cost'], 1)

    def test_lock_can_prevent_cash_target_and_blocked_new_allocation_stays_cash(self):
        result = engine.rebalance({'A': .7, 'B': .3}, {'A'}, {'B', 'C'}, {'B'}, .5, .001425, .004425, 0,
                                  allocation_fraction=.5)
        self.assertEqual(result['holdings'], {'A': .7})
        # Selling B pays fees, so locked A occupies more than 70% of post-fee NAV.
        self.assertAlmostEqual(result['open_exposure'], .7 / (1 - .3 * .004425))
        result = engine.rebalance({'A': 1}, set(), {'A', 'C'}, {'A'}, 1, 0, 0, 0, allocation_fraction=.5)
        self.assertAlmostEqual(result['holdings']['A'], .75)
        self.assertAlmostEqual(result['cash'], .25)
        self.assertEqual(result['blocked_orders'], ['C'])

    def test_costs_are_solved_in_post_cost_nav_not_borrowed_from_cash(self):
        result = engine.rebalance({'A': .8, 'B': .2}, set(), {'A', 'B'}, {'A', 'B'}, 1, .001425, .004425, 0,
                                  allocation_fraction=.5)
        self.assertAlmostEqual(result['holdings']['A'] / result['post_nav'], .65)
        self.assertAlmostEqual(result['holdings']['B'] / result['post_nav'], .35)
        self.assertGreater(result['cost'], 0)
        self.assertGreaterEqual(result['cash'], 0)

    def test_fraction_one_keeps_default_records_exact(self):
        dates, signals, prices = inputs(18)
        one = engine.simulate(dates, signals, er.EventReturns(prices), {}, {d: 1 for d in signals}, .001425, .004425)
        explicit = engine.simulate(dates, signals, er.EventReturns(prices), {}, {d: 1 for d in signals}, .001425, .004425,
                                   allocation_fraction=1)
        self.assertEqual(one, explicit)

    def test_future_inputs_cannot_change_half_update_prefix(self):
        dates, signals, prices = inputs(18)
        early = engine.simulate(dates, signals, er.EventReturns(prices), {}, {d: .5 for d in signals}, .001425, .004425,
                                allocation_fraction=.5)
        prices[dates[-1], 'A']['open'] *= 2
        signals[dates[-2]]['ids'] = ['B']
        later = engine.simulate(dates, signals, er.EventReturns(prices, [('A', dates[-1], 'dividend', 100, 95)]),
                                {}, {d: .5 for d in signals}, .001425, .004425, allocation_fraction=.5)
        self.assertEqual(early[:-2], later[:-2])

    def test_invalid_fraction_rejected(self):
        for fraction in (0, -.1, 1.1, float('nan')):
            with self.assertRaisesRegex(ValueError, 'allocation fraction'):
                engine.rebalance({}, set(), {'A'}, {'A'}, 1, 0, 0, 1, allocation_fraction=fraction)

    def test_decimal_affine_solver_matches_blended_accounting(self):
        rng = random.Random(917)
        with localcontext() as ctx:
            ctx.prec = 60
            for _ in range(40):
                values = {str(i): rng.uniform(.01, .2) for i in range(7)}
                selected = {'0', '2', '3', '4', 'new'}
                exposure = rng.random()
                expected = audit.affine_allocation({s: audit.D(v) for s, v in values.items()}, {'1'}, selected, {'1', 'new'},
                                                   audit.D(exposure), audit.D(.001425), audit.D(.004425), audit.D(.2),
                                                   allocation_fraction=audit.D(.5))
                actual = engine.rebalance(values, {'1'}, selected, set(values) - {'1'}, exposure, .001425, .004425, .2,
                                          allocation_fraction=.5)
                self.assertAlmostEqual(actual['cash'], float(expected[1]), places=12)
                self.assertAlmostEqual(actual['cost'], float(expected[2]), places=12)
                for sid, value in expected[0].items():
                    self.assertAlmostEqual(actual['holdings'][sid], float(value), places=12)

    def test_roster_and_counterfactual_visibility_without_changing_selected_names(self):
        report = report_fixture(12)
        for dataset in report['datasets'].values():
            data = dataset['allocation']
            self.assertEqual(set(data['cases']), {'STANDARD_0', 'STANDARD_10', 'ZERO_FRICTION'})
            for case in data['cases'].values():
                self.assertEqual(set(case['profiles']), {'EQUAL', 'BLEND50'})
                for arm in case['profiles']['EQUAL']['paths']:
                    eq = case['profiles']['EQUAL']['paths'][arm]
                    mixed = case['profiles']['BLEND50']['paths'][arm]
                    self.assertEqual([r['signal']['ids'] for r in eq], [r['signal']['ids'] for r in mixed])
                    if arm == 'CASH':
                        self.assertTrue(all(r['nav'] == 1 for r in mixed))
            for profiles in data['attribution'].values():
                for arms in profiles.values():
                    self.assertTrue(all(v['max_identity_residual'] == 0 for v in arms.values()))

    def test_no_friction_static_market_has_zero_paired_statistics_without_float_t(self):
        cfg = lab.load_config()
        days = list(range(24))
        signals = {d: {'ids': ['A', 'B', 'C'], 'regime': 0} for d in days}
        prices = {(d, s): {'open': 100.0, 'close': 100.0} for d in days for s in ('A', 'B', 'C')}
        paths = {p['id']: {'FULL': engine.simulate(days, signals, er.EventReturns(prices), {}, {d: 1 for d in days}, 0, 0,
                                                  allocation_fraction=p['fraction'])} for p in cfg['allocation_profiles']}
        case = allocation.case_diagnostics(paths, days, cfg, lab.path_summary)
        stats = case['paired']['BLEND50']['FULL']['summary']['return_pp']['4']
        self.assertEqual(stats['mean'], 0)
        self.assertEqual(stats['se'], 0)
        self.assertIsNone(stats['t'])

    def test_forward_looks_and_ledgers_exclude_counterfactual_and_preserve_raw_sources(self):
        report = report_fixture(44)
        self.assertTrue(all(v['ready'] for v in report['allocation_forward_looks']))
        self.assertTrue(all(set(v['cases']) == {'STANDARD_0', 'STANDARD_10'} for v in report['allocation_forward_looks']))
        with tempfile.TemporaryDirectory() as folder:
            lab.freeze_reviews(folder, report)
            files = sorted(Path(folder).rglob('*.json'))
            original = {p: p.read_bytes() for p in files}
            data = report['datasets']['forward']['allocation']['cases']['STANDARD_0']['profiles']['BLEND50']['paths']['FULL']
            data[-1]['nav'] += .01
            lab.freeze_reviews(folder, report)
            self.assertEqual(original, {p: p.read_bytes() for p in files})
            data[0]['inputs']['quotes'][0]['open'] += .000000000001
            with self.assertRaisesRegex(ValueError, 'history drift'):
                lab.freeze_reviews(folder, report)
            self.assertEqual(original, {p: p.read_bytes() for p in files})

    def test_compact_report_does_not_duplicate_raw_paths_in_allocation_looks(self):
        report = lab.compact_report(report_fixture(44))
        for look in report['allocation_forward_looks']:
            for case in look['cases'].values():
                self.assertTrue(all('paths' not in p for p in case['profiles'].values()))

    def test_independent_audit_detects_missing_scenario_and_false_attribution(self):
        dates, signals, prices = inputs(12)
        report = report_fixture(12)
        bundle = dates, {k: signals for k in lab.LABELS}, er.EventReturns(prices), {}, {}
        independent_prices = {key: {k: audit.D(v) for k, v in p.items()} for key, p in prices.items()}
        with mock.patch.object(lab, 'load_inputs', return_value=bundle), \
             mock.patch.object(audit, 'decimal_prices', return_value=(independent_prices, {})), localcontext() as ctx:
            ctx.prec = 60
            self.assertTrue(audit.audit(report, None)['passed'])
            missing = copy.deepcopy(report)
            del missing['datasets']['replay']['allocation']['cases']['STANDARD_10']
            with self.assertRaisesRegex(ValueError, 'cost roster'):
                audit.audit(missing, None)
            target = report['datasets']['replay']['allocation']['attribution']['STANDARD_0']['BLEND50']['FULL']
            target['interaction_daily'][dates[1]] += .01
            self.assertFalse(audit.audit(report, None)['passed'])


if __name__ == '__main__':
    unittest.main()
