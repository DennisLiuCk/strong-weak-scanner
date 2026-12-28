"""Accounting, timing and missing-price adversaries for exposure research."""
import copy
import math
from pathlib import Path
import random
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import event_returns as er
import portfolio_engine as engine


def fixture(n=8):
    days = list(range(n))
    prices = {(d, s): {'open': 100.0, 'close': 100.0} for d in days for s in ('A', 'B')}
    signals = {d: {'ids': ['A'], 'regime': 0, 'receipt': {'source': 'fixture'}} for d in days}
    return days, prices, signals


def run(prices, signals, calendar=None, exclusions=None, exposures=None, events=(), b=0, s=0):
    calendar = calendar or sorted(signals)
    exposures = exposures or {d: 1 for d in signals}
    return engine.simulate(calendar, signals, er.EventReturns(prices, events), exclusions or {}, exposures, b, s)


class PortfolioEngineTests(unittest.TestCase):
    def test_first_purchase_accounts_for_cost_before_sizing(self):
        days, prices, signals = fixture()
        records = run(prices, signals, b=.001425, s=.004425)
        nav = 1 / 1.001425
        self.assertAlmostEqual(records[0]['nav'], nav, places=14)
        self.assertAlmostEqual(records[0]['cost'], 1 - nav, places=14)
        self.assertAlmostEqual(records[-1]['nav'], nav, places=13)
        self.assertAlmostEqual(records[0]['cash'], 0, places=14)
        self.assertEqual(len(records), len(days) - 1)

    def test_half_target_sale_has_exact_post_fee_nav_solution(self):
        result = engine.rebalance({'A': 1}, set(), {'A'}, {'A'}, .5, .001425, .004425, 0)
        expected = (1 - .004425) / (1 - .5 * .004425)
        self.assertAlmostEqual(result['post_nav'], expected, places=14)
        self.assertAlmostEqual(result['holdings']['A'], .5 * expected, places=14)
        self.assertAlmostEqual(result['cash'], .5 * expected, places=14)

    def test_selection_is_previous_day_and_first_mark_is_entry_intraday(self):
        days, prices, signals = fixture(4)
        signals[0]['ids'] = ['B']
        prices[1, 'B'] = {'open': 200, 'close': 220}
        prices[1, 'A'] = {'open': 10, 'close': 1000}
        records = run(prices, signals)
        self.assertEqual(set(records[0]['holdings']), {'B'})
        self.assertAlmostEqual(records[0]['nav'], 1.1)
        self.assertEqual(records[0]['signal_date'], 0)
        self.assertAlmostEqual(records[1]['pre_nav'], .5)  # B 220 -> next open 100
        self.assertEqual(set(records[1]['holdings']), {'A'})

    def test_exact_close_nav_includes_last_day_intraday_and_no_terminal_sale(self):
        days, prices, signals = fixture(3)
        prices[2, 'A']['close'] = 125
        records = run(prices, signals, s=.25)
        self.assertAlmostEqual(records[-1]['nav'], 1.25)
        self.assertTrue(records[-1]['holdings'])
        self.assertAlmostEqual(sum(r['cost'] for r in records), 0)

    def test_future_prices_events_and_signals_cannot_change_past_paths(self):
        days, prices, signals = fixture()
        early = run(prices, signals)
        prices[7, 'A'] = {'open': 1, 'close': 2000}
        signals[6]['ids'] = ['B']
        changed = run(prices, signals, events=[('A', 7, 'dividend', 200, 190)])
        self.assertEqual(early[:5], changed[:5])

    def test_event_on_entry_excluded_but_overnight_event_adjusted(self):
        days, prices, signals = fixture(4)
        for d in (1, 2, 3):
            prices[d, 'A'] = {'open': 90, 'close': 90}
        records = run(prices, signals, events=[('A', 1, 'dividend', 100, 90)])
        self.assertTrue(all(abs(r['nav'] - 1) < 1e-14 for r in records))
        prices[1, 'A'] = {'open': 100, 'close': 100}
        later = run(prices, signals, events=[('A', 2, 'dividend', 100, 90)])
        self.assertAlmostEqual(later[1]['nav'], 1)

    def test_unexplained_missing_price_fails_even_for_new_target(self):
        days, prices, signals = fixture()
        del prices[2, 'A']
        with self.assertRaisesRegex(ValueError, 'unexplained missing quote'):
            run(prices, signals)

    def test_unexplained_bad_close_may_not_be_dropped_or_zeroed(self):
        days, prices, signals = fixture()
        prices[3, 'A']['close'] = 0
        with self.assertRaisesRegex(ValueError, 'unexplained missing quote'):
            run(prices, signals)

    def test_verified_suspension_locks_asset_even_under_cash_target(self):
        days, prices, signals = fixture(5)
        for d in (2, 3):
            del prices[d, 'A']
        ex = {2: {'A': {'source': 'verified'}}, 3: {'A': {'source': 'verified'}}}
        schedules = {d: 1 if d == 0 else 0 for d in days}
        prices[4, 'A'] = {'open': 60, 'close': 65}
        records = run(prices, signals, exclusions=ex, exposures=schedules)
        for record in records[1:3]:
            self.assertEqual(record['locked'], ['A'])
            self.assertEqual(record['target_exposure'], 0)
            self.assertAlmostEqual(record['open_exposure'], 1)
            self.assertAlmostEqual(record['nav'], 1)
        self.assertAlmostEqual(records[3]['nav'], .6)
        self.assertAlmostEqual(records[3]['cash'], .6)
        self.assertEqual(records[3]['holdings'], {})

    def test_resumption_marks_event_and_gap_once_without_disappearing_loss(self):
        days, prices, signals = fixture(6)
        for d in (2, 3):
            prices.pop((d, 'A'))
        ex = {d: {'A': {'source': 'verified'}} for d in (2, 3)}
        for d in (4, 5):
            prices[d, 'A'] = {'open': 45, 'close': 45}
        records = run(prices, signals, exclusions=ex, events=[('A', 3, 'split', 100, 50)])
        self.assertAlmostEqual(records[3]['nav'], .9)
        self.assertAlmostEqual(records[4]['nav'], .9)
        self.assertAlmostEqual(records[3]['return_pp'], -10)
        self.assertEqual(records[3]['inputs']['overnight_marks'][0]['entry'], 1)

    def test_blocked_new_allocation_stays_cash_without_redistribution(self):
        days, prices, signals = fixture(3)
        signals[0]['ids'] = ['A', 'B']
        prices.pop((1, 'B'))
        records = run(prices, signals, exclusions={1: {'B': {'source': 'verified'}}})
        self.assertAlmostEqual(records[0]['cash'], .5)
        self.assertAlmostEqual(records[0]['holdings']['A'], .5)
        self.assertEqual(records[0]['blocked_orders'], ['B'])

    def test_partial_lock_consumes_target_budget_first(self):
        result = engine.rebalance({'A': .7, 'B': .3}, {'A'}, {'B'}, {'B'}, .5, 0, 0, 0)
        self.assertEqual(result['holdings'], {'A': .7})
        self.assertAlmostEqual(result['cash'], .3)
        self.assertAlmostEqual(result['open_exposure'], .7)

    def test_official_evidence_cannot_override_actual_quote(self):
        days, prices, signals = fixture()
        with self.assertRaisesRegex(ValueError, 'conflicts'):
            run(prices, signals, exclusions={2: {'A': {'source': 'verified'}}})

    def test_no_names_means_liquidate_and_keep_cash(self):
        days, prices, signals = fixture(4)
        signals[1]['ids'] = []
        records = run(prices, signals, b=.001425, s=.004425)
        self.assertEqual(records[1]['holdings'], {})
        self.assertAlmostEqual(records[1]['nav'], (1 - .004425) / (1 + .001425))

    def test_daily_rebalance_measures_currency_turnover_after_weight_drift(self):
        days, prices, signals = fixture(4)
        for row in signals.values():
            row['ids'] = ['A', 'B']
        prices[1, 'A']['close'] = 200
        prices[2, 'A']['open'] = prices[2, 'A']['close'] = 200
        records = run(prices, signals)
        self.assertAlmostEqual(records[1]['turnover'], .5 / 1.5)
        self.assertAlmostEqual(records[1]['holdings']['A'], .75)
        self.assertAlmostEqual(records[1]['holdings']['B'], .75)

    def test_missing_signal_and_bad_calendar_do_not_reset_cash(self):
        days, prices, signals = fixture()
        signals.pop(3)
        with self.assertRaisesRegex(ValueError, 'missing prior-day signal'):
            run(prices, signals, calendar=days)
        with self.assertRaisesRegex(ValueError, 'calendar'):
            run(prices, signals, calendar=list(reversed(days)))

    def test_order_invariance_and_random_cash_conservation(self):
        rng = random.Random(818)
        for _ in range(100):
            values = {str(i): rng.uniform(.001, .2) for i in range(8)}
            names = set(rng.sample(list(values), 5)) | {'new'}
            exposure = rng.random()
            result = engine.rebalance(values, {'0'}, names, set(values) - {'0'} | {'new'}, exposure, .002, .005, .3)
            reversed_result = engine.rebalance(dict(reversed(list(values.items()))), {'0'}, names,
                                               set(values) - {'0'} | {'new'}, exposure, .002, .005, .3)
            self.assertAlmostEqual(result['post_nav'], reversed_result['post_nav'], places=13)
            self.assertAlmostEqual(result['pre_nav'] - result['cost'],
                                   result['cash'] + sum(result['holdings'].values()), places=13)
            self.assertGreaterEqual(result['cash'], 0)

    def test_invalid_exposure_or_unclassified_holding_is_rejected(self):
        with self.assertRaisesRegex(ValueError, 'invalid exposure'):
            engine.rebalance({}, set(), {'A'}, {'A'}, 1.1, 0, 0, 1)
        with self.assertRaisesRegex(ValueError, 'unclassified'):
            engine.rebalance({'A': 1}, set(), set(), set(), 0, 0, 0, 0)


if __name__ == '__main__':
    unittest.main()
