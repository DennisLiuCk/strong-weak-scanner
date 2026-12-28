#!/usr/bin/env python3
"""Independent Decimal outcomes, rank moments and calendar HAC for P2 diagnostics.

Signal construction/inclusion is shared and separately audited by the existing
lab acceptance tool. This path does not call production outcome/correlation/
residualization/aggregation/HAC functions. It is a numerical check, not new data.
"""
import argparse
from collections import Counter, defaultdict
from contextlib import closing
from decimal import Decimal, localcontext
import gzip
import hashlib
import json
import math
import os
from pathlib import Path
import platform
import statistics as st
import sys

import db_ro
import incremental_research as study


def ranks(values):
    return [Decimal(1 + sum(v < a for v in values)) + Decimal(sum(v == a for v in values) - 1) / 2
            for a in values]


def rank_moments(candidate, future, control, minimum):
    if len(candidate) < minimum:
        return None
    a, y, x = [ranks(v) for v in (candidate, future, control)]
    a, y, x = [[u - sum(v) / len(v) for u in v] for v in (a, y, x)]
    aa, yy, xx = [sum(t * t for t in v) for v in (a, y, x)]
    ay, xy, ax = [sum(u * v for u, v in zip(p, q)) for p, q in ((a, y), (x, y), (a, x))]
    if not aa or not yy or not xx:
        return None
    rho_a, rho_x = ay / (aa * yy).sqrt(), xy / (xx * yy).sqrt()
    left, right = aa * xx - ax * ax, yy * xx - xy * xy
    # All moments are exact rational rank moments. Decimal 60 has tiny rounding
    # residues for non-terminating centers; below 1e-48 is numerical zero here.
    conditional = None if left < Decimal('1e-48') or right < Decimal('1e-48') else (
        (ay * xx - ax * xy) / (left * right).sqrt())
    return {'candidate_ic': float(rho_a), 'momentum_ic': float(rho_x),
            'delta_ic': float(rho_a - rho_x),
            'conditional_rank_ic': float(conditional) if conditional is not None else None}


def raw_outcomes(con, as_of):
    prices = {(r['date'], r['stock_id']): Decimal(str(r['open'])) for r in con.execute(
        'SELECT date,stock_id,open FROM price WHERE date<=? AND open>0', (as_of,))}
    events = defaultdict(list)
    for table, after in (('dividend_result', 'reference_price'), ('split_event', 'after_price')):
        for r in con.execute(f'SELECT date,stock_id,before_price,{after} FROM {table} WHERE date<=?', (as_of,)):
            events[r['stock_id']].append((r['date'], Decimal(str(r['before_price'])), Decimal(str(r[after]))))

    def outcome(stock, start, end):
        if (start, stock) not in prices or (end, stock) not in prices:
            return None
        ratio = prices[end, stock] / prices[start, stock]
        for day, before, after in events[stock]:
            if start < day <= end:
                ratio *= before / after
        # Match production's single final conversion, then calculate ranks with
        # independent moments. Decimal before this line never calls EventReturns.
        return float(ratio - 1)
    return outcome


def rebuild(bundle, cfg, dataset, horizon, outcome):
    calendar = bundle['calendar']
    ids = [s['id'] for s in cfg['strategies']]
    stock = {s: {} for s in ids}
    groups = {f: {} for f in study.GROUP_FIELDS}
    stock_exclusions, group_exclusions = {s: Counter() for s in ids}, Counter()
    for day in bundle['allowed'][dataset]:
        i = calendar.index(day)
        if i + 1 + horizon >= len(calendar):
            for count in stock_exclusions.values():
                count['not_mature'] += 1
            group_exclusions['not_mature'] += 1
            continue
        start, end = calendar[i + 1], calendar[i + 1 + horizon]
        if not bundle['signals'][dataset].get(day):
            for count in stock_exclusions.values():
                count['no_valid_signal_population'] += 1
        for group, population in bundle['signals'][dataset].get(day, {}).items():
            members = sorted(population)
            if len(members) < cfg['min_group']:
                for count in stock_exclusions.values():
                    count['small_group'] += 1
                continue
            future = [outcome(s, start, end) for s in members]
            if any(v is None for v in future):
                for count in stock_exclusions.values():
                    count['missing_endpoint_whole_group'] += 1
                continue
            for candidate in ids:
                metrics = rank_moments([population[s][candidate] for s in members], future,
                                       [population[s][study.STOCK_CONTROL] for s in members], cfg['min_group'])
                if metrics:
                    stock[candidate].setdefault(day, {})[group] = {**metrics, 'n_stocks': len(members)}
                else:
                    stock_exclusions[candidate]['constant_candidate_control_or_outcome'] += 1
        members = bundle['membership'][dataset].get(day, {})
        features = bundle['groups'][dataset][day]
        if set(members) != set(features) or len(features) < cfg['min_group']:
            group_exclusions['incomplete_group_census'] += 1
            continue
        if any(not study.lab.finite(r.get(k)) for r in features.values() for k in (*study.GROUP_FIELDS, study.GROUP_CONTROL)):
            group_exclusions['missing_group_feature_whole_date'] += 1
            continue
        future = {}
        for group, sids in members.items():
            values = [outcome(s, start, end) for s in sids]
            if not values or any(v is None for v in values):
                break
            future[group] = st.median(values)
        if set(future) != set(features):
            group_exclusions['missing_endpoint_whole_group_census_date'] += 1
            continue
        names = sorted(features)
        for field in study.GROUP_FIELDS:
            metrics = rank_moments([features[g][field] for g in names], [future[g] for g in names],
                                   [features[g][study.GROUP_CONTROL] for g in names], cfg['min_group'])
            if metrics:
                groups[field][day] = {'group_census': {**metrics, 'n_groups': len(names),
                                                      'n_stocks': sum(len(v) for v in members.values())}}
            else:
                group_exclusions['constant_pair_' + field] += 1
    return stock, groups, stock_exclusions, group_exclusions


def quadratic_se(series, lag, calendar):
    if len(series) < 3 * (lag + 1):
        return None
    positions = {d: i for i, d in enumerate(calendar)}
    center = st.mean(series.values())
    covariance = sum((v - center) * (w - center) * (1 - abs(positions[a] - positions[b]) / (lag + 1))
                     for a, v in series.items() for b, w in series.items()
                     if abs(positions[a] - positions[b]) <= lag)
    return math.sqrt(max(0, covariance)) / len(series)


def audit(con, report):
    cfg = report['config']
    bundle = study.load_inputs(con, cfg, report['as_of'])
    calendar = bundle['calendar']
    outcome = raw_outcomes(con, report['as_of'])
    if (report['evidence_role'] != 'retrospective_diagnostics_only_no_prospective_clock'
            or report['automatic_production_change'] is not False):
        raise AssertionError('new diagnostics cannot borrow a prospective clock')
    if report['diagnostic_horizons'] != sorted(set(cfg['horizons']) | {study.validation.HORIZON}):
        raise AssertionError('diagnostic horizons differ')
    if report['frozen_BASE_matches'] != bundle['frozen_BASE_matches']:
        raise AssertionError('formal baseline coverage differs')
    checks, max_error = 0, 0.0

    def check(actual, expected, label):
        nonlocal checks, max_error
        checks += 1
        if actual is None or expected is None:
            if actual is not expected:
                raise AssertionError(label + ': missing differs')
            return
        error = abs(actual - expected)
        max_error = max(max_error, error)
        if not math.isfinite(error) or error > 1e-9:
            raise AssertionError(f'{label}: error={error}')

    def check_pack(actual, series, horizon, label):
        if not series:
            check(actual, None, label)
            return
        days = sorted(series)
        if actual is None:
            raise AssertionError(label + ': missing summary')
        n = len(days)
        center = st.mean(series.values())
        se = quadratic_se(series, horizon - 1, calendar)
        positions = {d: i for i, d in enumerate(calendar)}
        expected = {'mean': center, 'se': se, 't': center / se if se else None,
                    'n_days': n, 'eff_obs': n / horizon,
                    'episodes': 1 + sum(positions[b] - positions[a] != 1 for a, b in zip(days, days[1:]))}
        expected['exploratory_t_threshold'] = next((threshold for upper, threshold in study.lab.sci.T_THRESHOLD
                                                    if n / horizon < upper), study.lab.sci.T_THRESHOLD_LARGE)
        for key, value in expected.items():
            check(actual[key], value, label + '/' + key)
        if actual['first'] != days[0] or actual['last'] != days[-1]:
            raise AssertionError(label + ': dates differ')
        for lag in sorted({horizon - 1, max(5, 2 * horizon - 1), max(10, 3 * horizon - 1)}):
            sensitivity = quadratic_se(series, lag, calendar)
            original = actual['lag_sensitivity'][str(lag)]
            check(original['se'], sensitivity, label + '/sensitivity')
            check(original['t'], center / sensitivity if sensitivity else None, label + '/sensitivity_t')

    for dataset, source in report['datasets'].items():
        if source['eligible_signal_dates'] != bundle['allowed'][dataset] or source['regimes'] != bundle['regimes'][dataset]:
            raise AssertionError('source date/regime differs')
        dates = bundle['allowed'][dataset]
        periods = {'all': dates, 'regime_0': [d for d in dates if bundle['regimes'][dataset][d] == 0],
                   'regime_1': [d for d in dates if bundle['regimes'][dataset][d] == 1]}
        for i in range(0, len(dates), cfg['test_days']):
            periods[f'block_{1 + i // cfg["test_days"]:02d}'] = dates[i:i + cfg['test_days']]
        if source['time_period_dates'] != periods:
            raise AssertionError('time partitions changed or selected after outcomes')
        if set(source['horizons']) != {str(h) for h in report['diagnostic_horizons']}:
            raise AssertionError('a horizon was removed')
        for horizon in report['diagnostic_horizons']:
            expected = rebuild(bundle, cfg, dataset, horizon, outcome)
            actual = source['horizons'][str(horizon)]
            if actual['groups']['coverage_exclusions'] != dict(expected[3]):
                raise AssertionError('group coverage exclusions differ')
            for layer, rebuilt in zip(('stocks', 'groups'), expected[:2]):
                original = actual[layer] if layer == 'stocks' else actual[layer]['candidates']
                if set(original) != set(rebuilt):
                    raise AssertionError('candidate roster differs')
                for candidate, cells in rebuilt.items():
                    result = original[candidate]
                    if layer == 'stocks' and result['coverage_exclusions'] != dict(expected[2][candidate]):
                        raise AssertionError('stock coverage exclusions differ')
                    if set(cells) != set(result['cells']):
                        raise AssertionError(f'{dataset}/{horizon}/{layer}/{candidate}: date inclusion differs')
                    for day, groups in cells.items():
                        if set(groups) != set(result['cells'][day]):
                            raise AssertionError('paired group inclusion differs')
                        for group, row in groups.items():
                            for key, value in row.items():
                                check(result['cells'][day][group][key], value, f'cell/{layer}/{candidate}/{key}')
                    daily = {}
                    for key in ('candidate_ic', 'momentum_ic', 'delta_ic', 'conditional_rank_ic'):
                        series = {d: st.mean(row[key] for row in groups.values() if row[key] is not None)
                                  for d, groups in cells.items() if any(row[key] is not None for row in groups.values())}
                        daily[key] = series
                        if set(result['daily'][key]) != set(series):
                            raise AssertionError('daily dates differ')
                        for day, value in series.items():
                            check(result['daily'][key][day], value, 'daily/' + key)
                        for period, dates in source['time_period_dates'].items():
                            check_pack(result['periods'][period][key], {d: v for d, v in series.items() if d in dates},
                                       horizon, f'{period}/{candidate}/{key}')
                    expected_removed = {g for rows in cells.values() for g in rows} if layer == 'stocks' else set()
                    if set(result['leave_one_group_out_delta_ic']) != expected_removed:
                        raise AssertionError('leave-one-group-out roster differs')
                    for removed, stats in result['leave_one_group_out_delta_ic'].items():
                        series = {d: st.mean(r['delta_ic'] for g, r in groups.items() if g != removed)
                                  for d, groups in cells.items() if any(g != removed for g in groups)}
                        check_pack(stats, series, horizon, 'leave_one_out/' + removed)
                    check(result['paired_group_days_coverage_only'], sum(len(v) for v in cells.values()), 'paired coverage')
                    check(result['conditional_group_days_coverage_only'],
                          sum(r['conditional_rank_ic'] is not None for groups in cells.values() for r in groups.values()),
                          'conditional coverage')
    return {'passed': True, 'checks': checks, 'max_absolute_error': max_error, 'tolerance': 1e-9,
            'independent_methods': ['Decimal raw endpoints/window events', 'rank cross-moment determinant partial correlation',
                                    'daily aggregation', 'calendar Bartlett quadratic form'],
            'shared': 'input inclusion and lab signal builder; independently checked by audit_experiment_lab',
            'not_established': 'independent market evidence, causal increment or net trading alpha'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--db', type=Path, default=study.ROOT / 'data/findmind.db')
    parser.add_argument('--report-dir', type=Path, default=study.ROOT / 'reports')
    args = parser.parse_args()
    study.lab.validate_output_paths(args.db, args.report_dir, args.report_dir / 'incremental_unused')
    payload = (args.report_dir / 'incremental_research_cells.json.gz').read_bytes()
    report = json.loads(gzip.decompress(payload))
    cfg = study.lab.load_config()
    if cfg != report['config'] or study.lab.check_registration(cfg) != report['lab_fingerprint']:
        raise ValueError('registered roster/source differs')
    sources = {name: hashlib.sha256((study.ROOT / name).read_text(encoding='utf-8')
                                   .replace('\r\n', '\n').encode('utf-8')).hexdigest() for name in study.SOURCE_FILES}
    if sources != report['method_sha256_lf']:
        raise ValueError('diagnostic sources differ; rerun analysis')
    compact = json.loads((args.report_dir / 'incremental_research.json').read_text(encoding='utf-8'))
    if compact != {**study.compact_report(report), 'cells_artifact_sha256': hashlib.sha256(payload).hexdigest()}:
        raise ValueError('compact report differs from cells')
    before = hashlib.sha256(args.db.read_bytes()).hexdigest()
    if before != report['db_sha256']:
        raise ValueError('DB differs from report')
    with localcontext() as context:
        context.prec = 60
        with closing(db_ro.connect(args.db)) as con:
            result = audit(con, report)
    if before != hashlib.sha256(args.db.read_bytes()).hexdigest():
        raise ValueError('database changed during audit')
    result.update({'method': report['method'], 'as_of': report['as_of'], 'db_sha256': before,
                   'cells_artifact_sha256': hashlib.sha256(payload).hexdigest(),
                   'auditor_sha256_lf': hashlib.sha256(Path(__file__).read_text(encoding='utf-8')
                                                     .replace('\r\n', '\n').encode('utf-8')).hexdigest(),
                   'environment': {'python': sys.version, 'platform': platform.platform(), 'utf8_mode': sys.flags.utf8_mode,
                                   'PYTHONUTF8': os.environ.get('PYTHONUTF8'),
                                   'PYTHONIOENCODING': os.environ.get('PYTHONIOENCODING')}})
    (args.report_dir / 'incremental_research_acceptance.json').write_bytes(study.lab.canonical(result))
    print(f"incremental independent audit: passed=True, checks={result['checks']}, max_error={result['max_absolute_error']}")


if __name__ == '__main__':
    main()
