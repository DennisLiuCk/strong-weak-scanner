#!/usr/bin/env python3
"""Paired stock and group incremental-information diagnostics, never new OOS.

Reuses the registered lab roster/horizons/warmup/segment length, without changing
any registered evaluator or clock. Every output is retrospective, even when its
inputs were frozen at publication. Pure stdlib, db_ro enforced, UTF-8/LF files.
"""
import argparse
from collections import Counter, defaultdict
from contextlib import closing
from fractions import Fraction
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
import evidence_status
from event_returns import EventReturns
import experiment_lab as lab
import score
import validation_progress as validation
from signal_structure import rankdata, spearman

ROOT = Path(__file__).resolve().parents[1]
STOCK_CONTROL = 'MOM20'
GROUP_CONTROL = 'rel20'
# Diagnostic columns, not strategy weights or a searched predictor combination.
GROUP_FIELDS = ('med_dip', 'breadth_f', 'breadth_t')
METHOD = 'paired-incremental-diagnostic-v1-20261107'
SOURCE_FILES = (*lab.SOURCE_FILES, 'scripts/validation_progress.py', 'scripts/event_returns.py', 'scripts/incremental_research.py')


def diagnostic_horizons(cfg):
    """Keep every lab window plus the existing formal horizon; no new search."""
    return sorted(set(cfg['horizons']) | {validation.HORIZON})


def centered_ranks(values):
    ranks = [Fraction(v) for v in rankdata(values)]
    average = sum(ranks) / len(ranks)
    return [r - average for r in ranks]


def conditional_rank_ic(candidate, future, control):
    """Pearson correlation of rank residuals after one linear rank control.

    Exact rational residualization prevents tiny rounding residues from turning
    perfectly redundant ranks into a spurious conditional IC. No cross-sectional
    p-values; daily aggregation supplies separate HAC uncertainty.
    """
    if not len(candidate) == len(future) == len(control) or len(candidate) < 3:
        raise ValueError('conditional ranks require aligned vectors')
    if any(not lab.finite(v) for series in (candidate, future, control) for v in series):
        raise ValueError('rank inputs must be finite')
    a, y, x = [centered_ranks(v) for v in (candidate, future, control)]
    xx = sum(v * v for v in x)
    if not xx:
        return None
    residuals = []
    for series in (a, y):
        coefficient = sum(u * v for u, v in zip(series, x)) / xx
        residuals.append([u - coefficient * v for u, v in zip(series, x)])
    ra, ry = residuals
    aa, yy = sum(v * v for v in ra), sum(v * v for v in ry)
    if not aa or not yy:
        return None
    return float(sum(a * b for a, b in zip(ra, ry))) / math.sqrt(float(aa * yy))


def paired_metrics(candidate, control, future, min_n):
    if not len(candidate) == len(control) == len(future):
        raise ValueError('paired IC populations differ')
    if any(not lab.finite(v) for series in (candidate, control, future) for v in series):
        raise ValueError('paired inputs must be finite')
    a, b = spearman(candidate, future, min_n), spearman(control, future, min_n)
    if a is None or b is None:
        return None
    return {'candidate_ic': a, 'momentum_ic': b, 'delta_ic': a - b,
            'conditional_rank_ic': conditional_rank_ic(candidate, future, control)}


def load_inputs(con, cfg, as_of=None):
    calendar, rows, frozen, runs, rejected, _, _ = lab.load_inputs(con, as_of)
    returns = EventReturns.from_connection(con, as_of)
    if not calendar:
        raise ValueError('empty calendar')
    current = evidence_status.current_score_runs(con, score.SCORE_EFFECTIVE_FROM)
    allowed = {'replay': calendar[cfg['warmup_days']:],
               'frozen_replay': sorted(d for d in current if d in calendar)}
    sources = {'replay': rows, 'frozen_replay': frozen}
    signals, membership, group_rows, regimes, signal_exclusions = {}, {}, {}, {}, {}
    receipts, baseline_checks = {}, 0
    for dataset, raw in sources.items():
        signals[dataset], signal_exclusions[dataset] = lab.build_signals(raw, cfg, calendar)
        membership[dataset] = {}
        for row in raw:
            day, group, sid = row['date'], row['grp'], row['stock_id']
            ids = membership[dataset].setdefault(day, {}).setdefault(group, set())
            if sid in ids:
                raise ValueError('duplicate raw membership')
            ids.add(sid)
        group_rows[dataset], regimes[dataset] = {}, {}
        for day in allowed[dataset]:
            if dataset == 'replay':
                groups = [dict(r) for r in con.execute('SELECT * FROM group_metrics WHERE date=? ORDER BY grp', (day,))]
                market = con.execute('SELECT date AS market_date,regime FROM market_daily WHERE date=?', (day,)).fetchone()
            else:
                run = current[day]
                items = [dict(r) for r in con.execute('SELECT * FROM oos_signal_snapshots WHERE snapshot_id=? ORDER BY stock_id',
                                                     (run['snapshot_id'],))]
                if (len(items) != run['stock_count'] or len({r['stock_id'] for r in items}) != len(items)
                        or any(r['date'] != day for r in items)):
                    raise ValueError(f'incomplete frozen stock snapshot: {day}')
                for item in items:
                    built = signals[dataset].get(day, {}).get(item['grp'], {}).get(item['stock_id'])
                    if built:
                        baseline_checks += 1
                        if built['BASE'] != item['composite_s']:
                            raise ValueError(f'frozen BASE differs from formal scorer: {day}/{item["stock_id"]}')
                groups = [dict(r) for r in con.execute('SELECT * FROM oos_group_snapshots WHERE snapshot_id=? ORDER BY grp',
                                                      (run['snapshot_id'],))]
                if len(groups) != run['group_count']:
                    raise ValueError(f'incomplete frozen group snapshot: {day}')
                market = con.execute('SELECT * FROM oos_market_snapshots WHERE snapshot_id=?', (run['snapshot_id'],)).fetchone()
                receipts[day] = {'snapshot_id': run['snapshot_id'], 'captured_at': run['captured_at'],
                                 'content_hash': run['content_hash'], 'stock_count': run['stock_count'],
                                 'group_count': run['group_count']}
            if market is None or market['market_date'] != day or market['regime'] not in (0, 1):
                raise ValueError(f'missing or stale regime: {day}')
            if not groups or len({r['grp'] for r in groups}) != len(groups):
                raise ValueError(f'missing or duplicate group inputs: {day}')
            if any(r['date'] != day for r in groups):
                raise ValueError(f'misaligned group date: {day}')
            group_rows[dataset][day] = {r['grp']: r for r in groups}
            regimes[dataset][day] = market['regime']
    return {'calendar': calendar, 'allowed': allowed, 'signals': signals, 'membership': membership,
            'groups': group_rows, 'regimes': regimes, 'returns': returns,
            'snapshot_receipts': receipts, 'frozen_BASE_matches': baseline_checks,
            'first_official_rejections': rejected, 'signal_context_exclusions': signal_exclusions}


def time_periods(allowed, regimes, cfg):
    periods = {'all': list(allowed), 'regime_0': [d for d in allowed if regimes[d] == 0],
               'regime_1': [d for d in allowed if regimes[d] == 1]}
    width = cfg['test_days']
    for i in range(0, len(allowed), width):
        days = allowed[i:i + width]
        periods[f'block_{i // width + 1:02d}'] = days
    return periods


def summarize_cells(cells, horizon, calendar, periods, *, leave_groups=True):
    """First average exact paired group cells within date, then equal-weight days."""
    metrics = ('candidate_ic', 'momentum_ic', 'delta_ic', 'conditional_rank_ic')
    daily = {key: {} for key in metrics}
    for day, groups in sorted(cells.items()):
        for key in metrics:
            values = [r[key] for r in groups.values() if r[key] is not None]
            if values:
                daily[key][day] = st.mean(values)
    def pack(series):
        result = lab.pack(series, horizon, calendar)
        if result is not None:
            result['exploratory_t_threshold'] = lab.sci.t_threshold(result['eff_obs'])
        return result
    summary = {name: {key: pack({d: v for d, v in values.items() if d in set(days)})
                      for key, values in daily.items()} for name, days in periods.items()}
    groups = sorted({g for rows in cells.values() for g in rows}) if leave_groups else []
    leave_one_out = {excluded: pack({d: st.mean(r['delta_ic'] for g, r in rows.items() if g != excluded)
                                     for d, rows in cells.items() if any(g != excluded for g in rows)}) for excluded in groups}
    return {'daily': daily, 'periods': summary, 'leave_one_group_out_delta_ic': leave_one_out,
            'paired_group_days_coverage_only': sum(len(v) for v in cells.values()),
            'conditional_group_days_coverage_only': sum(r['conditional_rank_ic'] is not None
                                                       for groups in cells.values() for r in groups.values())}


def calculate_stock(bundle, cfg, dataset, horizon):
    calendar, returns = bundle['calendar'], bundle['returns']
    positions = {d: i for i, d in enumerate(calendar)}
    ids = [s['id'] for s in cfg['strategies']]
    cells = {s: {} for s in ids}
    excluded = {s: Counter() for s in ids}
    for day in bundle['allowed'][dataset]:
        pos = positions[day]
        if pos + horizon + 1 >= len(calendar):
            for counts in excluded.values():
                counts['not_mature'] += 1
            continue
        entry, exit_day = calendar[pos + 1], calendar[pos + horizon + 1]
        if not bundle['signals'][dataset].get(day):
            for counts in excluded.values():
                counts['no_valid_signal_population'] += 1
        for group, population in sorted(bundle['signals'][dataset].get(day, {}).items()):
            stocks = sorted(population)
            if len(stocks) < cfg['min_group']:
                for counts in excluded.values():
                    counts['small_group'] += 1
                continue
            future = [returns.between(s, entry, exit_day) for s in stocks]
            if any(v is None for v in future):
                for counts in excluded.values():
                    counts['missing_endpoint_whole_group'] += 1
                continue
            control = [population[s][STOCK_CONTROL] for s in stocks]
            for candidate in ids:
                values = [population[s][candidate] for s in stocks]
                metrics = paired_metrics(values, control, future, cfg['min_group'])
                if metrics is None:
                    excluded[candidate]['constant_candidate_control_or_outcome'] += 1
                    continue
                cells[candidate].setdefault(day, {})[group] = {**metrics, 'n_stocks': len(stocks)}
    periods = time_periods(bundle['allowed'][dataset], bundle['regimes'][dataset], cfg)
    return {s: {**summarize_cells(cells[s], horizon, calendar, periods),
                'coverage_exclusions': dict(excluded[s]), 'cells': cells[s]} for s in ids}


def calculate_groups(bundle, cfg, dataset, horizon):
    calendar, returns = bundle['calendar'], bundle['returns']
    positions = {d: i for i, d in enumerate(calendar)}
    cells = {s: {} for s in GROUP_FIELDS}
    excluded = Counter()
    for day in bundle['allowed'][dataset]:
        pos = positions[day]
        if pos + horizon + 1 >= len(calendar):
            excluded['not_mature'] += 1
            continue
        entry, exit_day = calendar[pos + 1], calendar[pos + horizon + 1]
        members, groups = bundle['membership'][dataset].get(day, {}), bundle['groups'][dataset][day]
        if set(members) != set(groups) or len(groups) < cfg['min_group']:
            excluded['incomplete_group_census'] += 1
            continue
        if any(not lab.finite(r.get(k)) for r in groups.values() for k in (*GROUP_FIELDS, GROUP_CONTROL)):
            excluded['missing_group_feature_whole_date'] += 1
            continue
        future = {}
        for group, stocks in sorted(members.items()):
            rr = [returns.between(s, entry, exit_day) for s in sorted(stocks)]
            if not rr or any(v is None for v in rr):
                break
            future[group] = st.median(rr)
        if set(future) != set(groups):
            excluded['missing_endpoint_whole_group_census_date'] += 1
            continue
        names = sorted(groups)
        target = [future[g] for g in names]
        control = [groups[g][GROUP_CONTROL] for g in names]
        for field in GROUP_FIELDS:
            values = [groups[g][field] for g in names]
            metrics = paired_metrics(values, control, target, cfg['min_group'])
            if metrics is None:
                excluded['constant_pair_' + field] += 1
            else:
                cells[field][day] = {'group_census': {**metrics, 'n_groups': len(names),
                                                     'n_stocks': sum(len(v) for v in members.values())}}
    periods = time_periods(bundle['allowed'][dataset], bundle['regimes'][dataset], cfg)
    return {'candidates': {field: {**summarize_cells(v, horizon, calendar, periods, leave_groups=False), 'cells': v}
                           for field, v in cells.items()}, 'coverage_exclusions': dict(excluded)}


def analyze(con, cfg, as_of=None):
    bundle = load_inputs(con, cfg, as_of)
    report = {'method': METHOD, 'as_of': bundle['calendar'][-1], 'calendar': bundle['calendar'],
              'lab_protocol': cfg['protocol'], 'lab_fingerprint': lab.check_registration(cfg),
              'config': cfg, 'stock_control': STOCK_CONTROL, 'group_control': GROUP_CONTROL,
              'diagnostic_horizons': diagnostic_horizons(cfg),
              'formal_horizon_source': 'validation_progress.HORIZON',
              'group_candidates': list(GROUP_FIELDS), 'datasets': {},
              'frozen_BASE_matches': bundle['frozen_BASE_matches'],
              'snapshot_receipts': bundle['snapshot_receipts'],
              'first_official_rejections': bundle['first_official_rejections'],
              'signal_context_exclusions': bundle['signal_context_exclusions'],
              'db_query_only': con.execute('PRAGMA query_only').fetchone()[0],
              'evidence_role': 'retrospective_diagnostics_only_no_prospective_clock',
              'automatic_production_change': False,
              'method_sha256_lf': {name: hashlib.sha256((ROOT / name).read_text(encoding='utf-8')
                                                      .replace('\r\n', '\n').encode('utf-8')).hexdigest()
                                   for name in SOURCE_FILES}}
    for dataset in bundle['allowed']:
        report['datasets'][dataset] = {'eligible_signal_dates': bundle['allowed'][dataset],
                                       'regimes': bundle['regimes'][dataset],
                                       'time_period_dates': time_periods(bundle['allowed'][dataset], bundle['regimes'][dataset], cfg),
                                       'horizons': {str(h): {'stocks': calculate_stock(bundle, cfg, dataset, h),
                                                             'groups': calculate_groups(bundle, cfg, dataset, h)}
                                                    for h in diagnostic_horizons(cfg)}}
    return report


def compact_report(report):
    body = {**report, 'datasets': {}}
    for dataset, data in report['datasets'].items():
        body['datasets'][dataset] = {**data, 'horizons': {}}
        for horizon, values in data['horizons'].items():
            body['datasets'][dataset]['horizons'][horizon] = {
                'stocks': {s: {k: v for k, v in r.items() if k != 'cells'} for s, r in values['stocks'].items()},
                'groups': {**values['groups'], 'candidates': {
                    s: {k: v for k, v in r.items() if k != 'cells'} for s, r in values['groups']['candidates'].items()}}}
    return body


def render_markdown(report):
    lines = ['# 綜合分與族群籌碼的配對增量診斷', '',
             f"資料迄日 {report['as_of']}；方法 `{report['method']}`。", '',
             '**所有結果都是歷史診斷，不借用既有實驗或正式快照的前瞻時鐘。**正式權重、tier、cutoff 不變。',
             '個股以同日／同族群／同股票的候選 IC 減 MOM20 IC；候選或對照零變異時整對排除。',
             '族群以當日完整族群母體的未來成員報酬中位數作目標，既有 rel20 作動能對照。',
             '條件 rank-IC 是兩邊平均秩各對動能平均秩作線性回歸後的殘差相關；共線時不給數字。',
             '它只控制一個動能代理，不能當成因果、真實交易增量報酬或消除所有非線性／共同因子。', '',
             f"隔日開盤至 H 日後開盤，原價端點＋期間內事件；主 H={report['config']['primary_horizon']}，"
             f"全部診斷視窗 {report['diagnostic_horizons']}（含既有正式 H={validation.HORIZON}，不是新增 OOS）。",
             '個股先等權平均已配對族群 IC，再每交易日一個數；族群每天一個完整橫斷面 IC。',
             '日曆 HAC、n/F（啟發式，非量得獨立樣本）、連續段與 lag 敏感度皆保留；格數只描述覆蓋。',
             't 沿用既有分級探索門檻，不固定用 1.96；分級也不是多重／序列誤判率保證。',
             f"{report['config']['test_days']} 市場日分塊與既有 regime 全部保留；相鄰分塊的報酬窗口仍可能重疊，不是獨立確認。", '']
    def sample(stat):
        return f"{stat['n_days']}／{stat['eff_obs']:.2f}／{stat['episodes']}" if stat else '0／0／0'
    lines += ['## 主要問題的全期間讀數', '',
              '|資料桶|層級|H|候選|配對 ΔIC ±SE (t)|條件 rank-IC ±SE (t)|ΔIC 日數／n/F／段|條件日數／n/F／段|探索門檻 Δ／條件|',
              '|---|---|---:|---|---|---|---|---|---|']
    def threshold(stat):
        return f"{stat['exploratory_t_threshold']:.1f}" if stat else '—'
    for dataset, data in report['datasets'].items():
        for h in sorted({report['config']['primary_horizon'], validation.HORIZON}):
            values = data['horizons'][str(h)]
            for layer, candidates in (('stock', {s: values['stocks'][s] for s in ('BASE', 'NO_VOL')}),
                                       ('group', values['groups']['candidates'])):
                for candidate, result in candidates.items():
                    stats = result['periods']['all']
                    lines += [f"|{dataset}|{layer}|{h}|{candidate}|{lab.sci.fmt(stats['delta_ic'])}|"
                              f"{lab.sci.fmt(stats['conditional_rank_ic'])}|{sample(stats['delta_ic'])}|"
                              f"{sample(stats['conditional_rank_ic'])}|{threshold(stats['delta_ic'])}／"
                              f"{threshold(stats['conditional_rank_ic'])}|"]
    lines += ['', '## 全部候選、視窗與時間分段', '',
              '|資料桶|層級|H|候選|期間|候選 IC ±SE (t)|動能 IC ±SE (t)|配對 ΔIC ±SE (t)|條件 rank-IC ±SE (t)|ΔIC 日數／n/F／段|條件日數／n/F／段|',
              '|---|---|---:|---|---|---|---|---|---|---|---|']
    for dataset, data in report['datasets'].items():
        for horizon, values in data['horizons'].items():
            for layer, results in (('stock', values['stocks']), ('group', values['groups']['candidates'])):
                for candidate, result in results.items():
                    for period, stats in result['periods'].items():
                        lines += [f"|{dataset}|{layer}|{horizon}|{candidate}|{period}|"
                                  + '|'.join(lab.sci.fmt(stats[k]) for k in ('candidate_ic', 'momentum_ic', 'delta_ic', 'conditional_rank_ic'))
                                  + f"|{sample(stats['delta_ic'])}|{sample(stats['conditional_rank_ic'])}|"]
    lines += ['', '## 邊界、覆蓋與重現', '',
              '現行母體重播有存活／分組／修訂／設計偏誤；正式首次及時同規格快照僅凍結當時輸入，',
              '新條件 IC 設計當時未知。新統計不會增加獨立市場樣本；不使用橫斷面股票筆數做 t 檢定。',
              '個股缺任一端點排除整個族群配對；族群缺任一成員端點排除整個族群母體的日期。',
              '排除可能與停牌／壓力行情有關，結果只適用可觀測完整端點的母體，不能補零或延伸成資金回測。',
              '所有覆蓋排除、日序列、個股比較移除各族群結果與較長 lag 敏感度在 JSON；所有配對格保留在 gzip。',
              'MOM20 對自己的 ΔIC=0、條件 IC 不可估是共線性的機械事實，不是方法成功或失敗。',
              '同一個條件 IC 與 ΔIC 可能因共線性有不同有效日期，必須各自讀樣本數。',
              '本表不校準多重／序列檢定；不挑最好候選／H／分塊，不把未顯著差異當成等效或非劣。',
              '研究取捨沿用實驗室的固定檢視；這份新診斷不自動改候選、前瞻登錄或正式策略。', '',
              '定義參考：[SAS 部分 Spearman 相關說明](https://documentation.sas.com/api/collections/pgmsascdc/v_023/docsets/procstat/content/procstat.pdf?locale=da)。',
              '此處不用其橫斷面 p 值，另按日聚合及 HAC 估誤差。', '']
    if 'environment' in report:
        env = report['environment']
        lines += [f"環境：Python {env['python'].split()[0]}／{env['platform']}；utf8_mode={env['utf8_mode']}，"
                  f"PYTHONUTF8={env['PYTHONUTF8']}，PYTHONIOENCODING={env['PYTHONIOENCODING']}。", '']
    return '\n'.join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--db', type=Path, default=ROOT / 'data/findmind.db')
    parser.add_argument('--as-of', help='outcome cutoff only; not an old data vintage')
    parser.add_argument('--out-dir', type=Path, default=ROOT / 'reports')
    args = parser.parse_args()
    lab.validate_output_paths(args.db, args.out_dir, args.out_dir / 'incremental_unused')
    cfg = lab.load_config()
    before = hashlib.sha256(args.db.read_bytes()).hexdigest()
    with closing(db_ro.connect(args.db)) as con:
        report = analyze(con, cfg, args.as_of)
    if hashlib.sha256(args.db.read_bytes()).hexdigest() != before:
        raise ValueError('database changed during analysis')
    report['db_sha256'] = before
    report['environment'] = {'python': sys.version, 'platform': platform.platform(),
                             'utf8_mode': sys.flags.utf8_mode,
                             'PYTHONUTF8': os.environ.get('PYTHONUTF8'),
                             'PYTHONIOENCODING': os.environ.get('PYTHONIOENCODING')}
    args.out_dir.mkdir(parents=True, exist_ok=True)
    payload = gzip.compress(lab.canonical(report), mtime=0)
    (args.out_dir / 'incremental_research_cells.json.gz').write_bytes(payload)
    compact = compact_report(report)
    compact['cells_artifact_sha256'] = hashlib.sha256(payload).hexdigest()
    (args.out_dir / 'incremental_research.json').write_bytes(lab.canonical(compact))
    (args.out_dir / 'incremental_research.md').write_bytes(render_markdown(report).encode('utf-8'))
    print(f"{METHOD}: as_of={report['as_of']}, frozen_BASE_matches={report['frozen_BASE_matches']}; retrospective only, DB unchanged")


if __name__ == '__main__':
    main()
