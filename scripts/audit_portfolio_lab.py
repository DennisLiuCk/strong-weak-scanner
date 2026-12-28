#!/usr/bin/env python3
"""Independent Decimal marks and piecewise-affine self-financing portfolio audit.

Shares official signal/exclusion inclusion with portfolio_lab. Outcome arithmetic,
trade solver, NAV accounting and HAC covariance are separately implemented here.
This checks calculations, not source correctness, fills, causality of market risk,
or predictive efficacy. Pure stdlib; DB reads enforced by db_ro.
"""
import argparse
from contextlib import closing
from decimal import Decimal, localcontext
import gzip
import hashlib
import json
import math
import os
from pathlib import Path
import platform
import statistics
import sys

import db_ro
import portfolio_lab as lab

D = lambda v: Decimal(str(v))


def affine_allocation(values, locked, selected, unavailable, exposure, buy, sell, cash,
                      *, allocation_fraction=Decimal(1)):
    """Exact piecewise-linear solution, independent of engine's bisection."""
    total = cash + sum(values.values(), Decimal(0))
    fixed = sum((values[s] for s in locked), Decimal(0))
    names = selected - locked
    n = len(names)
    liquid = sorted((set(values) | selected) - unavailable)
    retained = sum((values.get(s, Decimal(0)) for s in names), Decimal(0))
    weights = {s: ((1 - allocation_fraction) * values.get(s, Decimal(0)) / retained
                   + allocation_fraction / n) if retained else Decimal(1) / n for s in names}
    breaks = {Decimal(0), total}
    if exposure and n:
        breaks.add(max(Decimal(0), min(total, fixed / exposure)))
        for sid in liquid:
            if sid in names:
                cross = (values.get(sid, Decimal(0)) / weights[sid] + fixed) / exposure
                breaks.add(max(Decimal(0), min(total, cross)))
    bounds = sorted(breaks)
    root = None
    for left, right in zip(bounds, bounds[1:]):
        mid = (left + right) / 2
        active = n and exposure * mid > fixed
        slope, intercept = Decimal(0), Decimal(0)
        for sid in liquid:
            a = exposure * weights[sid] if sid in names and active else Decimal(0)
            b = -fixed * weights[sid] if sid in names and active else Decimal(0)
            old = values.get(sid, Decimal(0))
            sign, rate = (1, buy) if a * mid + b >= old else (-1, sell)
            slope += sign * rate * a
            intercept += sign * rate * (b - old)
        candidate = (total - intercept) / (1 + slope)
        if left <= candidate <= right:
            root = candidate
            break
    if root is None:
        raise ValueError('independent affine solver found no feasible root')
    budget = max(exposure * root - fixed, Decimal(0))
    result = {s: values[s] for s in sorted(locked)}
    trades = []
    for sid in liquid:
        target = budget * weights[sid] if sid in names else Decimal(0)
        delta = target - values.get(sid, Decimal(0))
        if target:
            result[sid] = target
        if delta:
            trades.append({'stock_id': sid, 'side': 'buy' if delta > 0 else 'sell',
                           'notional': abs(delta), 'cost': abs(delta) * (buy if delta > 0 else sell)})
    cost = sum((t['cost'] for t in trades), Decimal(0))
    rest = total - cost - sum(result.values(), Decimal(0))
    if rest < -D('1e-48'):
        raise ValueError('independent cash would be negative')
    return result, max(rest, Decimal(0)), cost, trades, total


def decimal_prices(con, as_of):
    prices = {(r['date'], r['stock_id']): {k: D(r[k]) if r[k] is not None else None
                                         for k in ('open', 'close')}
              for r in con.execute('SELECT date,stock_id,open,close FROM price WHERE date<=?', (as_of,))}
    events = {}
    for table, kind, after in (('dividend_result', 'dividend', 'reference_price'),
                               ('split_event', 'split', 'after_price')):
        for r in con.execute(f'SELECT date,stock_id,before_price,{after} FROM {table} WHERE date<=?', (as_of,)):
            events.setdefault(r['stock_id'], []).append((r['date'], kind, D(r['before_price']), D(r[after])))
    for items in events.values():
        items.sort()
    return prices, events


def decimal_path(calendar, signals, prices, events, exclusions, exposure, buy, sell,
                 *, allocation_fraction=Decimal(1)):
    if not signals:
        return []
    first = calendar.index(min(signals)) + 1
    last = min(calendar.index(max(signals)) + 1, len(calendar) - 1)
    cash, nav = Decimal(1), Decimal(1)
    assets, anchors, records = {}, {}, []
    for pos in range(first, last + 1):
        day, previous = calendar[pos], calendar[pos - 1]
        selected = set(signals[previous]['ids'])
        unavailable = set(exclusions.get(day, {}))
        locked = set(assets) & unavailable
        inputs = {'quotes': [], 'overnight_marks': []}
        for sid in sorted(set(assets) | selected):
            quote = prices.get((day, sid), {})
            inputs['quotes'].append({'stock_id': sid,
                                     'open': float(quote['open']) if quote.get('open') is not None else None,
                                     'close': float(quote['close']) if quote.get('close') is not None else None,
                                     'exclusion': exclusions.get(day, {}).get(sid)})
        for sid in sorted(assets):
            if sid in locked:
                continue
            origin, field = anchors[sid]
            ratio = prices[day, sid]['open'] / prices[origin, sid][field]
            window_events = []
            for event_day, kind, before, after in events.get(sid, []):
                if origin < event_day <= day:
                    ratio *= before / after
                    window_events.append({'stock_id': sid, 'date': event_day, 'kind': kind,
                                          'before': float(before), 'after': float(after)})
            inputs['overnight_marks'].append({'stock_id': sid, 'entry': origin, 'entry_field': field,
                                              'entry_price': float(prices[origin, sid][field]),
                                              'exit_price': float(prices[day, sid]['open']),
                                              'events': window_events})
            assets[sid] *= ratio
        assets, cash, fee, trades, pre = affine_allocation(
            assets, locked, selected, unavailable, D(exposure[previous]), D(buy), D(sell), cash,
            allocation_fraction=allocation_fraction)
        open_exp = sum(assets.values(), Decimal(0)) / (pre - fee)
        anchors = {s: anchors[s] if s in locked else (day, 'open') for s in assets}
        for sid in sorted(assets):
            if sid in locked:
                continue
            assets[sid] *= prices[day, sid]['close'] / prices[day, sid]['open']
            anchors[sid] = (day, 'close')
        current = cash + sum(assets.values(), Decimal(0))
        equity = current - cash
        blocked = sorted((selected - locked) & unavailable) if D(exposure[previous]) * (pre - fee) > sum(
            (assets[s] for s in locked), Decimal(0)) else []
        records.append({'date': day, 'signal_date': previous, 'signal': signals[previous],
                        'allocation_fraction': float(allocation_fraction),
                        'target_exposure': float(exposure[previous]), 'locked': sorted(locked),
                        'blocked_orders': blocked, 'inputs': inputs,
                        'nav': float(current), 'cash': float(cash), 'cost': float(fee),
                        'pre_nav': float(pre), 'post_nav': float(pre - fee),
                        'return_pp': float((current / nav - 1) * 100),
                        'open_exposure': float(open_exp),
                        'close_exposure': float(sum(assets.values(), Decimal(0)) / current),
                        'turnover': float(sum((t['notional'] for t in trades), Decimal(0)) / pre),
                        'fee_rate_pp': float(fee / pre * 100),
                        'max_stock_weight_nav_pp': float(max(assets.values(), default=Decimal(0)) / current * 100),
                        'equity_hhi': float(sum((v / equity) ** 2 for v in assets.values())) if equity else None,
                        'holdings': {s: float(v) for s, v in assets.items()},
                        'trades': [{**t, 'notional': float(t['notional']), 'cost': float(t['cost'])} for t in trades]})
        nav = current
    return records


def quadratic_summary(values, dates, calendar, lag):
    """Direct Bartlett quadratic form at real calendar distances, no stats_ci."""
    n = len(values)
    if not n:
        return None
    mean = statistics.mean(values)
    positions = {d: i for i, d in enumerate(calendar)}
    obs = [(positions[d], v - mean) for d, v in zip(dates, values)]
    variance = sum((1 - abs(a - b) / (lag + 1)) * x * y
                   for a, x in obs for b, y in obs if abs(a - b) <= lag) / (n * n)
    se = math.sqrt(max(variance, 0)) if n / (lag + 1) >= 3 else None
    return {'mean': mean, 'se': se, 't': mean / se if se else None,
            'n_days': n, 'eff_obs': n / (lag + 1),
            'episodes': 1 + sum(b[0] - a[0] != 1 for a, b in zip(obs, obs[1:]))}


def audit(report, con):
    cfg = report['config']
    calendar, datasets, _shared_returns, exclusions, rejected = lab.load_inputs(con, cfg, report['as_of'])
    if calendar != report['calendar'] or rejected != report['rejected_signals']:
        raise ValueError('signal/calendar source mismatch')
    prices, events = decimal_prices(con, report['as_of'])
    checks, max_error, failures = 0, 0.0, []

    def compare(left, right, label, tolerance=1e-9):
        nonlocal checks, max_error
        checks += 1
        if left is None or right is None:
            if left is not right:
                failures.append(label + ': missing mismatch')
            return
        error = abs(left - right)
        max_error = max(max_error, error)
        if not math.isfinite(error) or error > tolerance:
            failures.append(f'{label}: error={error}')

    for dataset, signals in datasets.items():
        stored = report['datasets'][dataset]
        if stored['signal_dates'] != sorted(signals):
            failures.append(dataset + ': signal set differs')
        for slip in cfg['slippage_bps']:
            case = stored['cases'][str(slip)]
            schedules = {a['id']: {d: a['correction' if s['regime'] else 'normal'] for d, s in signals.items()}
                         for a in cfg['arms']}
            used = [calendar[i - 1] for i in range(1, len(calendar)) if calendar[i - 1] in signals]
            for arm in cfg['matched_target_diagnostics']:
                target = sum((D(schedules[arm][d]) for d in used), Decimal(0)) / len(used) if used else Decimal(0)
                schedules['MATCH_' + arm] = {d: target for d in signals}
            rebuilt = {}
            for arm, schedule in schedules.items():
                independent = decimal_path(calendar, signals, prices, events, exclusions, schedule,
                                           D(cfg['buy_fee']) + D(slip) / 10000,
                                           D(cfg['sell_fee']) + D(slip) / 10000)
                rebuilt[arm] = independent
                actual = case['paths'][arm]
                if len(actual) != len(independent):
                    failures.append(dataset + '/' + arm + ': path length')
                    continue
                for i, (a, b) in enumerate(zip(actual, independent)):
                    label = f'{dataset}/{slip}/{arm}/{i}'
                    if a['date'] != b['date']:
                        failures.append(label + ': date differs')
                    for field in ('nav', 'cash', 'cost', 'pre_nav', 'post_nav', 'return_pp',
                                  'open_exposure', 'close_exposure', 'turnover', 'target_exposure'):
                        compare(a[field], b[field], label + '/' + field)
                    for field in ('signal_date', 'signal', 'inputs', 'locked', 'blocked_orders'):
                        checks += 1
                        if a[field] != b[field]:
                            failures.append(label + ': ' + field + ' differs')
                    if set(a['holdings']) != set(b['holdings']):
                        failures.append(label + ': holdings differ')
                    for sid, value in b['holdings'].items():
                        compare(a['holdings'].get(sid), value, label + '/holding/' + sid)
                    # Ignore zero-scale float noise trades; all economically nonzero
                    # notionals and costs are still checked stock by stock, side by side.
                    for field in ('notional', 'cost'):
                        def aggregate(ts):
                            output = {}
                            for t in ts:
                                key = (t['stock_id'], t['side'])
                                output[key] = output.get(key, 0.0) + t[field]
                            return output
                        x, y = aggregate(a['trades']), aggregate(b['trades'])
                        for key in x.keys() | y.keys():
                            compare(x.get(key, 0.0), y.get(key, 0.0), label + '/' + field + '/' + str(key))
                summary = case['summaries'][arm]
                if independent:
                    peak, dd = 1.0, 0.0
                    for record in independent:
                        peak = max(peak, record['nav'])
                        dd = min(dd, record['nav'] / peak - 1)
                    compare(summary['cumulative_return_pp'], (independent[-1]['nav'] - 1) * 100,
                            dataset + '/' + arm + '/cumulative')
                    compare(summary['max_drawdown_pp'], dd * 100, dataset + '/' + arm + '/drawdown')
                    aggregates = {
                        'mean_target_exposure': statistics.mean(r['target_exposure'] for r in independent),
                        'mean_open_exposure': statistics.mean(r['open_exposure'] for r in independent),
                        'mean_close_exposure': statistics.mean(r['close_exposure'] for r in independent),
                        'sum_turnover_two_way': sum(r['turnover'] for r in independent),
                        'cost_initial_nav_pp': sum(r['cost'] for r in independent) * 100,
                        'stale_holding_stock_days': sum(len(r['locked']) for r in independent),
                        'blocked_order_stock_days': sum(len(r['blocked_orders']) for r in independent)}
                    for field, value in aggregates.items():
                        compare(summary[field], value, dataset + '/' + arm + '/' + field)
                else:
                    compare(summary['n_days'], 0, dataset + '/' + arm + '/empty')
                for lag in cfg['hac_lags']:
                    stats = quadratic_summary([r['return_pp'] for r in independent],
                                              [r['date'] for r in independent], calendar, lag)
                    original = summary['daily'][str(lag)]
                    if stats is None:
                        if original is not None:
                            failures.append(dataset + '/' + arm + ': empty daily summary')
                        continue
                    for field in stats:
                        compare(original[field], stats[field], dataset + '/' + arm + '/daily/' + field)
            for pair, groups in case['paired'].items():
                left, right = pair.split('_minus_')
                a, b = rebuilt[left], rebuilt[right]
                for group, stats in groups.items():
                    indices = [i for i in range(len(a)) if group == 'all'
                               or (group == 'full_up_days_ex_post' and b[i]['return_pp'] > 0)
                               or (group == 'full_down_days_ex_post' and b[i]['return_pp'] < 0)]
                    for lag in cfg['hac_lags']:
                        expected = quadratic_summary([a[i]['return_pp'] - b[i]['return_pp'] for i in indices],
                                                     [a[i]['date'] for i in indices], calendar, lag)
                        actual = stats[str(lag)]
                        if expected is None:
                            if actual is not None:
                                failures.append(pair + ': empty pair')
                        else:
                            for field in expected:
                                compare(actual[field], expected[field], pair + '/' + group + '/' + field)
            if dataset == 'forward':
                for look in report['forward_looks']:
                    n = look['n']
                    ready = len(rebuilt['FULL']) >= n
                    if look['ready'] != ready or look['remaining'] != max(0, n - len(rebuilt['FULL'])):
                        failures.append(f'forward look {n}: maturity differs')
                    if not ready:
                        if look['cases']:
                            failures.append(f'forward look {n}: premature results')
                        continue
                    fixed = look['cases'][str(slip)]
                    for arm in (a['id'] for a in cfg['arms']):
                        records = rebuilt[arm][:n]
                        summary = fixed['summaries'][arm]
                        compare(summary['n_days'], n, f'look/{n}/{arm}/count')
                        compare(summary['cumulative_return_pp'], (records[-1]['nav'] - 1) * 100,
                                f'look/{n}/{arm}/cumulative')
                        peak, dd = 1.0, 0.0
                        for record in records:
                            peak = max(peak, record['nav'])
                            dd = min(dd, record['nav'] / peak - 1)
                        compare(summary['max_drawdown_pp'], dd * 100, f'look/{n}/{arm}/drawdown')
                        for lag in cfg['hac_lags']:
                            expected = quadratic_summary([r['return_pp'] for r in records],
                                                         [r['date'] for r in records], calendar, lag)
                            for field in expected:
                                compare(summary['daily'][str(lag)][field], expected[field],
                                        f'look/{n}/{arm}/{lag}/{field}')
                    for pair, groups in fixed['paired'].items():
                        left, right = pair.split('_minus_')
                        a, b = rebuilt[left][:n], rebuilt[right][:n]
                        for group, stats in groups.items():
                            indices = [i for i in range(n) if group == 'all'
                                       or (group == 'full_up_days_ex_post' and b[i]['return_pp'] > 0)
                                       or (group == 'full_down_days_ex_post' and b[i]['return_pp'] < 0)]
                            for lag in cfg['hac_lags']:
                                expected = quadratic_summary([a[i]['return_pp'] - b[i]['return_pp'] for i in indices],
                                                             [a[i]['date'] for i in indices], calendar, lag)
                                actual = stats[str(lag)]
                                if expected is None:
                                    if actual is not None:
                                        failures.append(f'look/{n}/{pair}: empty pair')
                                else:
                                    for field in expected:
                                        compare(actual[field], expected[field], f'look/{n}/{pair}/{lag}/{field}')
    import audit_allocation_research
    extra = audit_allocation_research.audit(report, datasets, calendar, prices, events, exclusions,
                                            decimal_path, quadratic_summary)
    checks += extra['checks']
    max_error = max(max_error, extra['max_absolute_error'])
    failures.extend(extra['failures'])
    return {'passed': not failures, 'checks': checks, 'max_absolute_error': max_error,
            'failures': failures[:30], 'failure_count': len(failures),
            'tolerance': 1e-9, 'arithmetic': 'Decimal(precision=60) raw endpoints and in-window events',
            'trade_solver': 'piecewise-affine root, not production bisection',
            'hac': 'independent direct calendar Bartlett quadratic form',
            'shared': 'signal and official exclusion inclusion; config and registration',
            'does_not_establish': 'independent market evidence, real fills, source accuracy or effective risk timing'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--db', type=Path, default=lab.ROOT / 'data/findmind.db')
    parser.add_argument('--report-dir', type=Path, default=lab.ROOT / 'reports')
    args = parser.parse_args()
    lab.validate_output_paths(args.db, args.report_dir, args.report_dir / 'portfolio_reviews')
    path = args.report_dir / 'portfolio_lab_paths.json.gz'
    payload = path.read_bytes()
    report = json.loads(gzip.decompress(payload))
    summary = json.loads((args.report_dir / 'portfolio_lab.json').read_text(encoding='utf-8'))
    cfg = lab.load_config()
    fingerprint = lab.check_registration(cfg)
    if cfg != report['config'] or fingerprint != report['fingerprint']:
        raise ValueError('report does not match active registered config/source')
    if summary != {**lab.compact_report(report), 'path_artifact_sha256': hashlib.sha256(payload).hexdigest()}:
        raise ValueError('compact report does not match paths')
    before = hashlib.sha256(args.db.read_bytes()).hexdigest()
    if report['db_sha256'] != before:
        raise ValueError('database differs from report; rerun both analysis and audit')
    with localcontext() as context:
        context.prec = 60
        with closing(db_ro.connect(args.db)) as con:
            result = audit(report, con)
    if before != hashlib.sha256(args.db.read_bytes()).hexdigest():
        raise ValueError('database changed during independent audit')
    result.update({'protocol': report['protocol'], 'as_of': report['as_of'],
                   'db_sha256': before, 'path_artifact_sha256': hashlib.sha256(payload).hexdigest(),
                   'auditor_sha256_lf': hashlib.sha256(Path(__file__).read_text(encoding='utf-8')
                                                     .replace('\r\n', '\n').encode('utf-8')).hexdigest(),
                   'allocation_auditor_sha256_lf': hashlib.sha256((lab.ROOT / 'scripts/audit_allocation_research.py')
                                                                .read_text(encoding='utf-8').replace('\r\n', '\n')
                                                                .encode('utf-8')).hexdigest(),
                   'environment': {'python': sys.version, 'platform': platform.platform(),
                                   'utf8_mode': sys.flags.utf8_mode,
                                   'PYTHONUTF8': os.environ.get('PYTHONUTF8'),
                                   'PYTHONIOENCODING': os.environ.get('PYTHONIOENCODING')}})
    (args.report_dir / 'portfolio_lab_acceptance.json').write_bytes(lab.canonical(result))
    print(f"portfolio independent audit: passed={result['passed']}, checks={result['checks']}, max_error={result['max_absolute_error']}")
    if not result['passed']:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
