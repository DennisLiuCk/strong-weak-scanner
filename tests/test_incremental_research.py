"""Paired populations, collinearity, time partitions and independent P2 math."""
import copy
from decimal import Decimal, localcontext
from pathlib import Path
import random
import sys
import unittest
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import audit_incremental_research as audit
import event_returns
import incremental_research as study


def fixture(n=24):
    days = [f'2026-{1 + i // 28:02d}-{1 + i % 28:02d}' for i in range(n)]
    cfg = study.lab.load_config()
    ids = [s['id'] for s in cfg['strategies']]
    signals, members, group_rows, prices, regimes = {}, {}, {}, {}, {}
    for d, day in enumerate(days):
        signals[day], members[day], group_rows[day] = {}, {}, {}
        regimes[day] = int(d % 7 < 3)
        for g in range(6):
            group = 'G' + str(g)
            signals[day][group], members[day][group] = {}, set()
            group_rows[day][group] = {'rel20': g * .01, 'med_dip': (g + d % 4) % 6,
                                       'breadth_f': ((g + d) % 6) / 5, 'breadth_t': ((g * 2 + d) % 6) / 5}
            for i in range(6):
                sid = f'{g}_{i}'
                members[day][group].add(sid)
                values = {s: i + ((d + i + g + k) % 3) / 2 for k, s in enumerate(ids)}
                values['MOM20'] = i
                signals[day][group][sid] = values
                p = 100 + 2 * g + 3 * i + d * (i + 1) + (d % 5) * g * d / 20
                prices[day, sid] = {'open': p, 'close': p}
    bundle = {'calendar': days, 'allowed': {k: days for k in ('replay', 'frozen_replay')},
              'signals': {k: signals for k in ('replay', 'frozen_replay')},
              'membership': {k: members for k in ('replay', 'frozen_replay')},
              'groups': {k: group_rows for k in ('replay', 'frozen_replay')},
              'regimes': {k: regimes for k in ('replay', 'frozen_replay')},
              'returns': event_returns.EventReturns(prices), 'snapshot_receipts': {},
              'frozen_BASE_matches': 0, 'first_official_rejections': {}, 'signal_context_exclusions': {}}
    return cfg, bundle


class IncrementalResearchTests(unittest.TestCase):
    def test_perfect_rank_redundancy_has_no_conditional_ic_in_both_paths(self):
        control = [1, 1, 2, 3, 5, 5, 8]
        future = [4, 1, 6, 8, 2, 3, 7]
        self.assertIsNone(study.conditional_rank_ic(control, future, control))
        with localcontext() as ctx:
            ctx.prec = 60
            self.assertIsNone(audit.rank_moments(control, future, control, 6)['conditional_rank_ic'])
        self.assertIsNone(study.conditional_rank_ic([1] * 7, future, control))
        self.assertIsNone(study.conditional_rank_ic(future, control, control))

    def test_partial_rank_formula_agrees_with_independent_determinants(self):
        rng = random.Random(4126)
        with localcontext() as ctx:
            ctx.prec = 60
            for _ in range(40):
                a, b, x = [[rng.randrange(6) for _ in range(11)] for _ in range(3)]
                expected = audit.rank_moments(a, b, x, 6)['conditional_rank_ic']
                self.assertAlmostEqual(study.conditional_rank_ic(a, b, x), expected, places=13)

    def test_row_order_cannot_create_a_conditional_signal(self):
        a, b, x = [1, 3, 2, 5, 1, 3], [6, 1, 2, 3, 2, 4], [1, 2, 3, 4, 5, 6]
        expected = study.conditional_rank_ic(a, b, x)
        order = [5, 3, 2, 1, 4, 0]
        self.assertEqual(expected, study.conditional_rank_ic(*[[v[i] for i in order] for v in (a, b, x)]))

    def test_unpaired_lengths_nonfinite_and_constants_cannot_hide(self):
        with self.assertRaisesRegex(ValueError, 'populations differ'):
            study.paired_metrics([1] * 6, [2] * 5, [3] * 6, 6)
        with self.assertRaisesRegex(ValueError, 'finite'):
            study.paired_metrics([1, 2, 3, 4, 5, float('nan')], list(range(6)), list(range(6)), 6)
        self.assertIsNone(study.paired_metrics([1] * 6, list(range(6)), list(range(6)), 6))

    def test_pairwise_group_exclusion_preserves_the_control_sample(self):
        cfg, bundle = fixture(8)
        first = bundle['calendar'][0]
        for values in bundle['signals']['replay'][first]['G0'].values():
            values['BASE'] = 1
        result = study.calculate_stock(bundle, cfg, 'replay', 1)
        self.assertNotIn('G0', result['BASE']['cells'][first])
        self.assertIn('G0', result['MOM20']['cells'][first])
        expected = sum(v['momentum_ic'] for v in result['BASE']['cells'][first].values()) / 5
        self.assertAlmostEqual(result['BASE']['daily']['momentum_ic'][first], expected)

    def test_one_missing_stock_endpoint_removes_whole_group_and_sector_date(self):
        cfg, bundle = fixture(8)
        first, entry = bundle['calendar'][:2]
        bundle['returns'].prices[entry, '0_0']['open'] = None
        stocks = study.calculate_stock(bundle, cfg, 'replay', 1)
        self.assertNotIn('G0', stocks['BASE']['cells'].get(first, {}))
        groups = study.calculate_groups(bundle, cfg, 'replay', 1)
        self.assertTrue(all(first not in r['cells'] for r in groups['candidates'].values()))
        self.assertGreater(groups['coverage_exclusions']['missing_endpoint_whole_group_census_date'], 0)

    def test_missing_group_feature_or_membership_does_not_shrink_the_census(self):
        cfg, bundle = fixture(8)
        first = bundle['calendar'][0]
        bundle['groups']['replay'][first]['G0']['med_dip'] = None
        result = study.calculate_groups(bundle, cfg, 'replay', 1)
        self.assertEqual(result['coverage_exclusions']['missing_group_feature_whole_date'], 1)
        bundle['groups']['replay'][first]['G0']['med_dip'] = 1
        del bundle['membership']['replay'][first]['G0']
        result = study.calculate_groups(bundle, cfg, 'replay', 1)
        self.assertEqual(result['coverage_exclusions']['incomplete_group_census'], 1)

    def test_future_price_event_or_signal_cannot_rewrite_past_cells(self):
        cfg, bundle = fixture(10)
        original = study.calculate_stock(bundle, cfg, 'replay', 1)
        last = bundle['calendar'][-1]
        prices = copy.deepcopy(bundle['returns'].prices)
        prices[last, '0_0']['open'] *= 10
        bundle['returns'] = event_returns.EventReturns(prices, [('0_0', last, 'dividend', 100, 90)])
        bundle['signals']['replay'][last]['G1']['1_1']['BASE'] = 100
        changed = study.calculate_stock(bundle, cfg, 'replay', 1)
        for candidate in original:
            cutoff = bundle['calendar'][6]
            self.assertEqual({d: v for d, v in original[candidate]['cells'].items() if d <= cutoff},
                             {d: v for d, v in changed[candidate]['cells'].items() if d <= cutoff})

    def test_time_blocks_use_signal_calendar_and_keep_partial_tail(self):
        cfg, bundle = fixture(24)
        dates = bundle['calendar']
        periods = study.time_periods(dates, bundle['regimes']['replay'], cfg)
        self.assertEqual(periods['block_01'], dates[:15])
        self.assertEqual(periods['block_02'], dates[15:])
        self.assertEqual(periods['regime_0'] + periods['regime_1'] != dates, True)
        self.assertEqual(set(periods['regime_0']) | set(periods['regime_1']), set(dates))
        self.assertEqual(study.diagnostic_horizons(cfg), [1, 3, 5, 10])

    def test_group_census_is_not_falsely_reported_as_leave_one_sector_out(self):
        cfg, bundle = fixture(8)
        result = study.calculate_groups(bundle, cfg, 'replay', 1)
        self.assertTrue(all(r['leave_one_group_out_delta_ic'] == {} for r in result['candidates'].values()))

    def test_hac_uses_real_date_gaps_and_primary_sample_gate(self):
        cfg, bundle = fixture(24)
        dates = bundle['calendar']
        cells = {d: {'G': {'candidate_ic': .2, 'momentum_ic': .1, 'delta_ic': .1,
                            'conditional_rank_ic': None}} for d in dates[::2]}
        result = study.summarize_cells(cells, 5, dates, {'all': dates})
        delta = result['periods']['all']['delta_ic']
        self.assertTrue(delta['se_blocked'])
        self.assertIsNone(delta['se'])
        self.assertEqual(delta['episodes'], 12)
        self.assertEqual(delta['exploratory_t_threshold'], 4.0)
        self.assertIsNone(result['periods']['all']['conditional_rank_ic'])

    def test_end_to_end_independent_audit_catches_tampered_cells_and_time_selection(self):
        cfg, bundle = fixture(18)
        con = mock.Mock()
        con.execute.return_value.fetchone.return_value = (1,)
        with mock.patch.object(study, 'load_inputs', return_value=bundle), \
             mock.patch.object(study.lab, 'check_registration', return_value={}):
            report = study.analyze(con, cfg)
        def outcome(sid, start, end):
            return float(Decimal(str(bundle['returns'].prices[end, sid]['open'])) /
                         Decimal(str(bundle['returns'].prices[start, sid]['open'])) - 1)
        with mock.patch.object(study, 'load_inputs', return_value=bundle), \
             mock.patch.object(audit, 'raw_outcomes', return_value=outcome), localcontext() as ctx:
            ctx.prec = 60
            self.assertTrue(audit.audit(None, report)['passed'])
            tampered = copy.deepcopy(report)
            tampered['datasets']['replay']['time_period_dates']['block_01'] = bundle['calendar'][1:15]
            with self.assertRaisesRegex(AssertionError, 'partitions changed'):
                audit.audit(None, tampered)
            target = report['datasets']['replay']['horizons']['1']['stocks']['BASE']['cells']
            next(iter(next(iter(target.values())).values()))['delta_ic'] += .01
            with self.assertRaises(AssertionError):
                audit.audit(None, report)


if __name__ == '__main__':
    unittest.main()
