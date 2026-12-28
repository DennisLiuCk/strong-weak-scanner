"""Independent validation of every allocation/cost/profile path and decomposition.

Reuses the Decimal price/accounting path and independent calendar quadratic form
from the parent auditor through explicit callbacks, never production portfolio
or aggregation functions. Numerical checks do not establish predictive efficacy.
"""
from decimal import Decimal
import math
import statistics
from stats_ci import T_THRESHOLD, T_THRESHOLD_LARGE


def audit(report, datasets, calendar, prices, events, exclusions, decimal_path, quadratic_summary):
    cfg = report['config']
    checks, max_error, failures = 0, 0.0, []
    precision = cfg['allocation_statistic_decimals']
    roster = {p['id']: p['fraction'] for p in cfg['allocation_profiles']}
    arm_ids = {a['id'] for a in cfg['arms']}
    reference = cfg['allocation_reference']
    scenarios = {s['id']: s for s in cfg['allocation_cost_scenarios']}

    def compare(a, b, label):
        nonlocal checks, max_error
        checks += 1
        if a is None or b is None:
            if a is not b:
                failures.append(label + ': missing differs')
            return
        error = abs(a - b)
        max_error = max(max_error, error)
        if not math.isfinite(error) or error > 1e-9:
            failures.append(f'{label}: error={error}')

    def stats(actual, series, label):
        days = sorted(series)
        for lag in cfg['hac_lags']:
            expected = quadratic_summary([round(series[d], precision) for d in days], days, calendar, lag)
            original = actual[str(lag)]
            if expected is None:
                compare(original, None, label + '/empty')
            else:
                expected['exploratory_t_threshold'] = next((t for bound, t in T_THRESHOLD if expected['eff_obs'] < bound),
                                                          T_THRESHOLD_LARGE)
                for key, value in expected.items():
                    compare(original[key], value, label + '/' + key)

    def measures(path):
        result, previous = {}, set()
        for r in path:
            selected = set(r['signal']['ids'])
            result[r['date']] = {'return_pp': r['return_pp'], 'fee_rate_pp': r['fee_rate_pp'],
                                'turnover_two_way': r['turnover'],
                                'max_stock_weight_nav_pp': r['max_stock_weight_nav_pp'],
                                'equity_hhi': r['equity_hhi'], 'open_exposure': r['open_exposure'],
                                'names_added': len(selected - previous), 'names_removed': len(previous - selected)}
            previous = selected
        return result

    def summary(actual, path, label):
        compare(actual['n_days'], len(path), label + '/n')
        stats(actual['daily'], {r['date']: r['return_pp'] for r in path}, label + '/daily')
        stats(actual['fee_rate_pp'], {r['date']: r['fee_rate_pp'] for r in path}, label + '/fee_rate')
        levels = measures(path)
        for key in ('max_stock_weight_nav_pp', 'equity_hhi'):
            values = [r[key] for r in levels.values() if r[key] is not None]
            expected = {'n_days': len(values), 'mean': statistics.mean(values) if values else None,
                        'min': min(values) if values else None, 'max': max(values) if values else None}
            for k, v in expected.items():
                compare(actual['concentration_path'][key][k], v, label + '/' + key + '/' + k)
        if not path:
            compare(actual['cumulative_return_pp'], None, label + '/empty_total')
            return
        peak, dd = 1.0, 0.0
        for r in path:
            peak = max(peak, r['nav'])
            dd = min(dd, r['nav'] / peak - 1)
        aggregates = {'cumulative_return_pp': (path[-1]['nav'] - 1) * 100, 'max_drawdown_pp': dd * 100,
                      'mean_target_exposure': statistics.mean(r['target_exposure'] for r in path),
                      'mean_open_exposure': statistics.mean(r['open_exposure'] for r in path),
                      'mean_close_exposure': statistics.mean(r['close_exposure'] for r in path),
                      'sum_turnover_two_way': sum(r['turnover'] for r in path),
                      'cost_initial_nav_pp': sum(r['cost'] for r in path) * 100,
                      'stale_holding_stock_days': sum(len(r['locked']) for r in path),
                      'blocked_order_stock_days': sum(len(r['blocked_orders']) for r in path)}
        for key, value in aggregates.items():
            compare(actual[key], value, label + '/' + key)

    def paired(actual, paths, label):
        rebuilt = {}
        if set(actual) != set(roster) - {reference}:
            failures.append(label + ': paired roster differs')
        for profile in roster:
            if profile == reference:
                continue
            rebuilt[profile] = {}
            if set(actual[profile]) != arm_ids:
                raise ValueError('allocation paired exposure arms differ')
            for arm in (a['id'] for a in cfg['arms']):
                a, b = measures(paths[profile][arm]), measures(paths[reference][arm])
                if set(a) != set(b):
                    raise ValueError('independent paired calendars differ')
                series = {key: {d: round(a[d][key] - b[d][key], precision) for d in a
                                if a[d][key] is not None and b[d][key] is not None}
                          for key in ('return_pp', 'fee_rate_pp', 'turnover_two_way', 'max_stock_weight_nav_pp',
                                      'equity_hhi', 'names_added', 'names_removed')}
                row = actual[profile][arm]
                for key, values in series.items():
                    if set(row['daily'][key]) != set(values):
                        failures.append(label + ': paired daily dates differ')
                    for day, value in values.items():
                        compare(row['daily'][key][day], value, label + '/' + key)
                    stats(row['summary'][key], values, label + '/' + key)
                gap = max((abs(a[d]['open_exposure'] - b[d]['open_exposure']) for d in a), default=0)
                compare(row['max_open_exposure_gap'], gap, label + '/exposure_gap')
                rebuilt[profile][arm] = series['return_pp']
        return rebuilt

    for dataset, signals in datasets.items():
        stored = report['datasets'][dataset]['allocation']
        if set(stored['cases']) != set(scenarios):
            raise ValueError('allocation cost roster differs')
        paths_by_case, pair_by_case = {}, {}
        for scenario, spec in scenarios.items():
            case = stored['cases'][scenario]
            if set(case['profiles']) != set(roster):
                raise ValueError('allocation profile roster differs')
            all_paths = {}
            buy = Decimal(str(cfg['buy_fee'])) * spec['fee_multiplier'] + Decimal(str(spec['slippage_bps'])) / 10000
            sell = Decimal(str(cfg['sell_fee'])) * spec['fee_multiplier'] + Decimal(str(spec['slippage_bps'])) / 10000
            for profile, fraction in roster.items():
                all_paths[profile] = {}
                if (set(case['profiles'][profile]['paths']) != arm_ids
                        or set(case['profiles'][profile]['summaries']) != arm_ids):
                    raise ValueError('allocation exposure roster differs')
                for arm in cfg['arms']:
                    label = f'allocation/{dataset}/{scenario}/{profile}/{arm["id"]}'
                    schedule = {d: arm['correction' if r['regime'] else 'normal'] for d, r in signals.items()}
                    expected = decimal_path(calendar, signals, prices, events, exclusions, schedule, buy, sell,
                                            allocation_fraction=Decimal(str(fraction)))
                    actual = case['profiles'][profile]['paths'][arm['id']]
                    all_paths[profile][arm['id']] = expected
                    if [r['date'] for r in actual] != [r['date'] for r in expected]:
                        raise ValueError(label + ': dates differ')
                    for a, b in zip(actual, expected):
                        for key in ('allocation_fraction', 'nav', 'cash', 'cost', 'pre_nav', 'post_nav', 'return_pp',
                                    'open_exposure', 'close_exposure', 'turnover', 'target_exposure'):
                            compare(a[key], b[key], label + '/' + key)
                        for key in ('signal_date', 'signal', 'inputs', 'locked', 'blocked_orders'):
                            checks += 1
                            if a[key] != b[key]:
                                failures.append(label + ': ' + key + ' differs')
                        if set(a['holdings']) != set(b['holdings']):
                            failures.append(label + ': holdings differ')
                        for sid in b['holdings']:
                            compare(a['holdings'].get(sid), b['holdings'][sid], label + '/holding/' + sid)
                        for key in ('notional', 'cost'):
                            def aggregate(trades):
                                result = {}
                                for t in trades:
                                    identity = t['stock_id'], t['side']
                                    result[identity] = result.get(identity, 0.0) + t[key]
                                return result
                            x, y = aggregate(a['trades']), aggregate(b['trades'])
                            for identity in x.keys() | y.keys():
                                compare(x.get(identity, 0.0), y.get(identity, 0.0), label + '/trade/' + key)
                    summary(case['profiles'][profile]['summaries'][arm['id']], expected, label)
            paths_by_case[scenario] = all_paths
            pair_by_case[scenario] = paired(case['paired'], all_paths, dataset + '/' + scenario)
        zero = pair_by_case[cfg['allocation_zero_cost_diagnostic']]
        if set(stored['attribution']) != set(scenarios) - {cfg['allocation_zero_cost_diagnostic']}:
            raise ValueError('allocation attribution cost roster differs')
        for scenario, profiles in stored['attribution'].items():
            if scenario == cfg['allocation_zero_cost_diagnostic']:
                raise ValueError('zero-friction scenario has no net-cost attribution')
            if set(profiles) != set(roster) - {reference}:
                raise ValueError('allocation attribution profile roster differs')
            for profile, arms in profiles.items():
                if set(arms) != arm_ids:
                    raise ValueError('allocation attribution exposure roster differs')
                for arm, row in arms.items():
                    net, gross = pair_by_case[scenario][profile][arm], zero[profile][arm]
                    interaction = {d: net[d] - gross[d] for d in net}
                    for key, series in (('net_delta_pp', net), ('frictionless_delta_pp', gross),
                                        ('cost_and_path_interaction_pp', interaction)):
                        stats(row[key], series, 'attribution/' + key)
                    for d, value in interaction.items():
                        compare(row['interaction_daily'][d], value, 'attribution/daily')
                    compare(row['max_identity_residual'], 0, 'attribution/identity')
        if dataset == 'forward':
            primary_n = len(paths_by_case[cfg['allocation_primary_cost']][reference]['FULL'])
            prospective = {s for s, v in scenarios.items() if v['prospective']}
            if [look['n'] for look in report['allocation_forward_looks']] != cfg['looks']:
                raise ValueError('allocation look roster differs')
            for look in report['allocation_forward_looks']:
                n = look['n']
                if look['ready'] != (primary_n >= n) or look['remaining'] != max(0, n - primary_n):
                    raise ValueError('allocation look maturity differs')
                if not look['ready']:
                    if look['cases']:
                        raise ValueError('premature allocation look results')
                    continue
                if set(look['cases']) != prospective:
                    raise ValueError('allocation forward cost cases differ')
                for scenario, case in look['cases'].items():
                    subset = {p: {a: rows[:n] for a, rows in arms.items()} for p, arms in paths_by_case[scenario].items()}
                    for p, arms in subset.items():
                        for arm, rows in arms.items():
                            summary(case['profiles'][p]['summaries'][arm], rows, f'allocation/look/{n}')
                    paired(case['paired'], subset, f'allocation/look/{n}/{scenario}')
    return {'checks': checks, 'max_absolute_error': max_error, 'failures': failures}
