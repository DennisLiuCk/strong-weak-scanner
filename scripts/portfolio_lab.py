#!/usr/bin/env python3
"""Read-only exposure research, with separate registration and first-N ledgers.

Retrospective portfolios built from frozen signals remain new-design replays.
No weights, tiers, scores, raw database, or archived pages are changed.
"""
import argparse
from contextlib import closing
import datetime as dt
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
import evidence_status
import event_returns
import portfolio_engine as engine
import score
import stats_ci as sci
import trading_status
import allocation_research as allocation

ROOT = Path(__file__).resolve().parents[1]
CONFIG_PATH = ROOT / 'config/portfolio_research.json'
REGISTRY_DIR = ROOT / 'config/experiment_registry'
SOURCE_FILES = ('scripts/portfolio_lab.py', 'scripts/portfolio_engine.py',
                'scripts/event_returns.py', 'scripts/stats_ci.py',
                'scripts/evidence_status.py', 'scripts/db_ro.py', 'scripts/score.py',
                'scripts/trading_status.py', 'scripts/suspension_events.py', 'scripts/allocation_research.py')
LABELS = {'replay': '歷史重播：現行母體、修訂後資料',
          'frozen_replay': '首次正式快照連續段重播（2026-12-18 起，不跨歷史缺口）：新資金設計，非其 OOS',
          'forward': '資金設計登錄後前瞻'}


def canonical(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True,
                       separators=(',', ':'), allow_nan=False) + '\n').encode('utf-8')


def digest(value):
    return hashlib.sha256(canonical(value)).hexdigest()


def load_config(path=CONFIG_PATH):
    cfg = json.loads(Path(path).read_text(encoding='utf-8'))['portfolio_research']
    if cfg['return_method'] != event_returns.METHOD:
        raise ValueError('portfolio return method mismatch')
    registered = dt.datetime.fromisoformat(cfg['registered_at'])
    if registered.tzinfo is None:
        raise ValueError('registration must include timezone')
    ids = [a['id'] for a in cfg['arms']]
    if len(ids) != len(set(ids)) or not {'FULL', 'HALF', 'CASH'} <= set(ids):
        raise ValueError('unique full, half, and cash controls required')
    if any(not math.isfinite(a[k]) or not 0 <= a[k] <= 1
           for a in cfg['arms'] for k in ('normal', 'correction')):
        raise ValueError('no shorting or leverage')
    controls = {a['id']: (a['normal'], a['correction']) for a in cfg['arms']}
    if any(controls[k] != (value, value) for k, value in (('FULL', 1), ('HALF', .5), ('CASH', 0))):
        raise ValueError('mechanical control budgets must remain full, half and cash')
    if cfg['primary_hac_lag'] not in cfg['hac_lags'] or any(l < 0 or int(l) != l for l in cfg['hac_lags']):
        raise ValueError('invalid HAC lags')
    if cfg['primary_slippage_bps'] not in cfg['slippage_bps'] or any(
            not math.isfinite(s) or s < 0 for s in cfg['slippage_bps']):
        raise ValueError('invalid slippage cases')
    if cfg['cash_daily_return'] != 0 or cfg['terminal_liquidation'] is not False:
        raise ValueError('unsupported cash or terminal policy')
    if cfg['selection'] != 'previous_market_day_confirmed_tier':
        raise ValueError('unsupported selection policy')
    if cfg['regime_source'] != 'existing_market_regime_no_new_threshold':
        raise ValueError('unsupported regime source')
    if cfg['replay_warmup_days'] < 0 or int(cfg['replay_warmup_days']) != cfg['replay_warmup_days']:
        raise ValueError('invalid replay warmup')
    if cfg['non_trading_policy'] != 'official_only_lock_carry_last_actual_mark':
        raise ValueError('unsupported missing-price policy')
    if not 0 <= cfg['buy_fee'] < 1 or not 0 <= cfg['sell_fee'] < 1:
        raise ValueError('invalid costs')
    if cfg['looks'] != sorted(set(cfg['looks'])) or min(cfg['looks']) < 1:
        raise ValueError('invalid fixed looks')
    if set(cfg['matched_target_diagnostics']) - set(ids):
        raise ValueError('unknown matched-target diagnostic')
    profiles = cfg['allocation_profiles']
    profile_ids = [p['id'] for p in profiles]
    if len(profile_ids) != len(set(profile_ids)) or cfg['allocation_reference'] not in profile_ids:
        raise ValueError('invalid allocation profile roster')
    if any(not math.isfinite(p['fraction']) or not 0 < p['fraction'] <= 1 for p in profiles):
        raise ValueError('invalid allocation fraction')
    if next(p for p in profiles if p['id'] == cfg['allocation_reference'])['fraction'] != 1:
        raise ValueError('allocation reference must be fully equal-weight')
    if cfg['allocation_rule'] != 'surviving_selected_equity_weights_blended_with_equal_weight':
        raise ValueError('unsupported allocation rule')
    precision = cfg['allocation_statistic_decimals']
    if not 0 <= precision <= 15 or int(precision) != precision:
        raise ValueError('invalid allocation difference precision')
    scenarios = {s['id']: s for s in cfg['allocation_cost_scenarios']}
    if len(scenarios) != len(cfg['allocation_cost_scenarios']):
        raise ValueError('duplicate allocation cost scenario')
    for spec in scenarios.values():
        if (spec['fee_multiplier'] not in (0, 1) or not math.isfinite(spec['slippage_bps'])
                or spec['slippage_bps'] < 0 or not isinstance(spec['prospective'], bool)):
            raise ValueError('invalid allocation cost scenario')
    zero = scenarios[cfg['allocation_zero_cost_diagnostic']]
    if zero['fee_multiplier'] != 0 or zero['slippage_bps'] != 0 or zero['prospective']:
        raise ValueError('zero friction must remain a non-prospective diagnostic')
    primary = scenarios[cfg['allocation_primary_cost']]
    if (primary['fee_multiplier'] != 1 or primary['slippage_bps'] != cfg['primary_slippage_bps']
            or not primary['prospective']):
        raise ValueError('primary allocation costs must match exposure baseline')
    return cfg


def source_fingerprint(cfg):
    sources = {p: hashlib.sha256((ROOT / p).read_text(encoding='utf-8')
                                .replace('\r\n', '\n').encode('utf-8')).hexdigest()
               for p in SOURCE_FILES}
    return {'config_sha256': digest(cfg), 'sources': sources,
            'spec_sha256': digest({'config': cfg, 'sources': sources})}


def check_registration(cfg, registry_dir=REGISTRY_DIR):
    expected = {'protocol': cfg['protocol'], 'registered_at': cfg['registered_at'],
                'config': cfg, **source_fingerprint(cfg)}
    stored = json.loads((Path(registry_dir) / (cfg['protocol'] + '.json')).read_text(encoding='utf-8'))
    if stored != expected:
        raise ValueError('portfolio registration/source drift; register a NEW protocol')
    return {k: expected[k] for k in ('config_sha256', 'sources', 'spec_sha256')}


def register(cfg, config_path=CONFIG_PATH, registry_dir=REGISTRY_DIR):
    target = Path(registry_dir) / (cfg['protocol'] + '.json')
    if target.exists():
        raise ValueError('protocol already registered; preserve old record')
    cfg = {**cfg, 'registered_at': dt.datetime.now(dt.timezone(dt.timedelta(hours=8))).isoformat(timespec='seconds')}
    receipt = {'protocol': cfg['protocol'], 'registered_at': cfg['registered_at'],
               'config': cfg, **source_fingerprint(cfg)}
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open('xb') as stream:
        stream.write(canonical(receipt))
    document = json.loads(Path(config_path).read_text(encoding='utf-8'))
    document['portfolio_research'] = cfg
    Path(config_path).write_bytes((json.dumps(document, ensure_ascii=False, indent=2) + '\n').encode('utf-8'))
    return receipt


def load_inputs(con, cfg, as_of=None):
    calendar = [r[0] for r in con.execute('SELECT date FROM market ORDER BY date')
                if as_of is None or r[0] <= as_of]
    if not calendar:
        raise ValueError('empty market calendar')
    cutoff = calendar[-1]
    universe = [r[0] for r in con.execute('SELECT stock_id FROM universe ORDER BY stock_id')]
    outcomes = event_returns.EventReturns.from_connection(con, cutoff)
    exclusions = {}
    for day in calendar:
        exclusions[day] = {r[0]: {'status': r[1], 'source': r[2], 'reason': r[3]}
                           for r in trading_status.verified_exclusions(con, day, universe)}
    replay = {}
    for day in calendar[cfg['replay_warmup_days']:]:
        rows = [dict(r) for r in con.execute(
            'SELECT stock_id,tier FROM daily_scores WHERE date=? ORDER BY stock_id', (day,))]
        expected = set(universe) - exclusions[day].keys()
        if {r['stock_id'] for r in rows} != expected:
            raise ValueError(f'incomplete replay scores: {day}')
        market = con.execute('SELECT regime FROM market_daily WHERE date=?', (day,)).fetchone()
        if market is None or market[0] not in (0, 1):
            raise ValueError(f'missing replay regime: {day}')
        replay[day] = {'ids': sorted(r['stock_id'] for r in rows if r['tier'] == cfg['tier']),
                       'regime': market[0], 'receipt': {'kind': 'restated',
                           'tier_rows_sha256': digest(rows), 'score_spec': score.score_spec_digest()}}
    frozen, rejected, snapshots = {}, {}, {}
    current = evidence_status.current_score_runs(con, cfg['score_cutoff'])
    for day, run in sorted(current.items()):
        if day not in calendar:
            continue
        rows = [dict(r) for r in con.execute(
            'SELECT stock_id,date,tier FROM oos_signal_snapshots WHERE snapshot_id=? ORDER BY stock_id',
            (run['snapshot_id'],))]
        market = con.execute('SELECT * FROM oos_market_snapshots WHERE snapshot_id=?',
                             (run['snapshot_id'],)).fetchone()
        if (not rows or len(rows) != run['stock_count']
                or len({r['stock_id'] for r in rows}) != len(rows)
                or any(r['date'] != day for r in rows) or market is None
                or market['market_date'] != day or market['regime'] not in (0, 1)):
            raise ValueError(f'incomplete frozen signal: {day}')
        receipt = {'kind': 'first_official', 'snapshot_id': run['snapshot_id'],
                   'captured_at': run['captured_at'], 'score_hash': run['score_hash'],
                   'content_hash': run['content_hash'], 'tier_rows_sha256': digest(rows),
                   'stock_count': run['stock_count'], 'universe_hash': run['universe_hash'],
                   'groups_hash': run['groups_hash'],
                   'market_snapshot': dict(market)}
        frozen[day] = {'ids': sorted(r['stock_id'] for r in rows if r['tier'] == cfg['tier']),
                       'regime': market['regime'], 'receipt': receipt}
        snapshots[day] = dict(run)
    for day, run in evidence_status.first_official_runs(con).items():
        if cfg['score_cutoff'] < day <= cutoff and day not in frozen:
            rejected[day] = 'late_or_incompatible_first_official'
    registered = dt.datetime.fromisoformat(cfg['registered_at'])
    forward = {day: row for day, row in frozen.items()
               if day > registered.astimezone(dt.timezone(dt.timedelta(hours=8))).date().isoformat()
               and dt.datetime.fromisoformat(snapshots[day]['captured_at']) > registered}
    return calendar, {'replay': replay, 'frozen_replay': frozen, 'forward': forward}, outcomes, exclusions, rejected


def summarize(values, dates, calendar, cfg):
    return {str(lag): sci.summarize(values, lag + 1, dates_used=dates, all_dates=calendar)
            for lag in cfg['hac_lags']}


def path_summary(records, calendar, cfg):
    if not records:
        return {'n_days': 0, 'cumulative_return_pp': None, 'max_drawdown_pp': None,
                'daily': {str(l): None for l in cfg['hac_lags']}}
    navs = [1.0] + [r['nav'] for r in records]
    peak, drawdown = 1.0, 0.0
    for nav in navs:
        peak = max(peak, nav)
        drawdown = min(drawdown, nav / peak - 1)
    dates = [r['date'] for r in records]
    return {'n_days': len(records), 'first_date': dates[0], 'last_date': dates[-1],
            'cumulative_return_pp': (navs[-1] - 1) * 100, 'max_drawdown_pp': drawdown * 100,
            'path_uncertainty': 'observed model path only; no SE for cumulative return or maximum drawdown',
            'daily': summarize([r['return_pp'] for r in records], dates, calendar, cfg),
            'mean_target_exposure': statistics.mean(r['target_exposure'] for r in records),
            'mean_open_exposure': statistics.mean(r['open_exposure'] for r in records),
            'mean_close_exposure': statistics.mean(r['close_exposure'] for r in records),
            'sum_turnover_two_way': sum(r['turnover'] for r in records),
            'cost_initial_nav_pp': sum(r['cost'] for r in records) * 100,
            'stale_holding_stock_days': sum(len(r['locked']) for r in records),
            'blocked_order_stock_days': sum(len(r['blocked_orders']) for r in records),
            'max_conservation_error': max(abs(r['conservation_error']) for r in records)}


def comparisons(paths, calendar, cfg):
    output = {}
    for arm, records in paths.items():
        if arm.startswith('MATCH_') or arm == 'FULL':
            continue
        refs = ['FULL'] + (['MATCH_' + arm] if 'MATCH_' + arm in paths else [])
        for ref in refs:
            other = paths[ref]
            if [r['date'] for r in records] != [r['date'] for r in other]:
                raise ValueError('paired path dates differ')
            diff = [a['return_pp'] - b['return_pp'] for a, b in zip(records, other)]
            dates = [r['date'] for r in records]
            # Ex-post FULL up/down splits reveal the price of sitting out rebounds.
            # They are diagnostics, never information available to the strategy.
            groups = {'all': list(range(len(records))),
                      'full_up_days_ex_post': [i for i, r in enumerate(other) if r['return_pp'] > 0],
                      'full_down_days_ex_post': [i for i, r in enumerate(other) if r['return_pp'] < 0]}
            if ref != 'FULL':
                groups = {'all': groups['all']}
            output[arm + '_minus_' + ref] = {
                key: summarize([diff[i] for i in indices], [dates[i] for i in indices], calendar, cfg)
                for key, indices in groups.items()}
    return output


def fixed_looks(cases, calendar, cfg):
    output = []
    n_days = len(cases[str(cfg['primary_slippage_bps'])]['paths']['FULL'])
    for n in cfg['looks']:
        ready = n_days >= n
        summary = {}
        if ready:
            for slip, case in cases.items():
                paths = {a: p[:n] for a, p in case['paths'].items() if not a.startswith('MATCH_')}
                summary[slip] = {'summaries': {a: path_summary(p, calendar, cfg) for a, p in paths.items()},
                                 'paired': comparisons(paths, calendar, cfg)}
        output.append({'n': n, 'ready': ready, 'remaining': max(0, n - n_days),
                       'cases': summary, 'action': 'review_research_only' if ready else 'collect'})
    return output


def analyze(con, cfg, fingerprint, as_of=None):
    calendar, datasets, outcomes, exclusions, rejected = load_inputs(con, cfg, as_of)
    report = {'protocol': cfg['protocol'], 'config': cfg, 'fingerprint': fingerprint,
              'as_of': calendar[-1], 'calendar': calendar, 'rejected_signals': rejected,
              'datasets': {}, 'design_status': 'research_only_no_automatic_adoption',
              'limitations': [
                  'Relative selection and absolute exposure are separate questions; reduced exposure alone can reduce losses.',
                  'Restated replay uses today\'s universe and revisions; survivorship, regime and design bias remain.',
                  'Frozen inputs were known then; this portfolio was designed now, so their replay is not portfolio OOS.',
                  'Fractional normalized return units use reference-price event adjustments, not share/cash-dividend settlement.',
                  'Next open fills, cash return 0 and 0/10 bps slippage are assumptions; no limit-up/down or capacity model.',
                  'Verified non-trading holdings stay locked at last actual marks; stale values can understate drawdown/volatility.',
                  'Costs occur on actual daily buys/sells; final holdings are marked, not liquidated, so later exit costs are excluded.',
                  'MATCH controls use ex-post average TARGET exposure, not exact achieved exposure; they are infeasible ex-ante diagnostics.',
                  'Daily HAC lags 4/10/20 are governance sensitivity scales, not holding horizons; n/(lag+1) is heuristic, not measured independence.',
                  'All arms, costs, looks and failed cases retained; exploratory comparisons are not multiple-testing-adjusted alpha evidence.'
              ]}
    for name, signals in datasets.items():
        cases = {}
        for slip in cfg['slippage_bps']:
            paths = {}
            schedules = {a['id']: {d: a['correction' if v['regime'] else 'normal'] for d, v in signals.items()}
                         for a in cfg['arms']}
            used_signals = [calendar[i - 1] for i in range(1, len(calendar)) if calendar[i - 1] in signals]
            for arm in cfg['matched_target_diagnostics']:
                average = statistics.mean(schedules[arm][d] for d in used_signals) if used_signals else 0
                schedules['MATCH_' + arm] = {d: average for d in signals}
            for arm, schedule in schedules.items():
                paths[arm] = engine.simulate(calendar, signals, outcomes, exclusions, schedule,
                                              cfg['buy_fee'] + slip / 10000,
                                              cfg['sell_fee'] + slip / 10000)
            cases[str(slip)] = {'paths': paths,
                                'summaries': {a: path_summary(p, calendar, cfg) for a, p in paths.items()},
                                'paired': comparisons(paths, calendar, cfg)}
        report['datasets'][name] = {'label': LABELS[name], 'signal_dates': sorted(signals), 'cases': cases}
        report['datasets'][name]['allocation'] = allocation.analyze(
            calendar, signals, outcomes, exclusions, cfg, cases, path_summary)
    report['forward_looks'] = fixed_looks(report['datasets']['forward']['cases'], calendar, cfg)
    report['allocation_forward_looks'] = allocation.fixed_looks(
        report['datasets']['forward']['allocation'], calendar, cfg, path_summary)
    return report


def freeze_reviews(folder, report):
    """Frozen FIRST N paths, not revised rolling windows. Future days cannot drift them.

    MATCH controls are excluded from forward looks and their immutable ledgers:
    their full-period target is ex-post and cannot be a prospective strategy.
    """
    target = Path(folder) / report['protocol']
    for n in report['config']['looks']:
        cases = report['datasets']['forward']['cases']
        primary = cases[str(report['config']['primary_slippage_bps'])]['paths']['FULL']
        if len(primary) < n:
            continue
        paths = {slip: {a: p[:n] for a, p in case['paths'].items() if not a.startswith('MATCH_')}
                 for slip, case in cases.items()}
        allocation_paths = {s['id']: {profile: {arm: path[:n] for arm, path in data['paths'].items()}
                                      for profile, data in report['datasets']['forward']['allocation']['cases'][s['id']]['profiles'].items()}
                            for s in report['config']['allocation_cost_scenarios'] if s['prospective']}
        start, end = primary[0]['signal_date'], primary[n - 1]['date']
        body = {'protocol': report['protocol'], 'spec': report['fingerprint'], 'n': n,
                'calendar': [d for d in report['calendar'] if start <= d <= end], 'paths': paths,
                'allocation_paths': allocation_paths,
                'interpretation': 'research checkpoint only; no automatic risk-rule adoption'}
        payload = canonical({'body': body, 'sha256': digest(body)})
        target.mkdir(parents=True, exist_ok=True)
        path = target / f'{n:03d}.json'
        if path.exists():
            if path.read_bytes() != payload:
                raise ValueError(f'portfolio first-N history drift: {path.name}')
        else:
            with path.open('xb') as stream:
                stream.write(payload)


def compact_report(report):
    return {**report, 'datasets': {name: {**data, 'cases': {
        slip: {k: v for k, v in case.items() if k != 'paths'} for slip, case in data['cases'].items()},
        'allocation': allocation.compact(data['allocation'])} for name, data in report['datasets'].items()},
        'allocation_forward_looks': [allocation.compact(look) for look in report['allocation_forward_looks']]}


def render_markdown(report):
    cfg = report['config']
    lag = str(cfg['primary_hac_lag'])
    lines = ['# 同名單曝險與資金路徑實驗', '',
             f"資料迄日 {report['as_of']}；登錄 {cfg['registered_at']}；版本 `{report['protocol']}`。", '',
             '配置更新與費用拆解另見 [allocation_research.md](allocation_research.md)。本頁保留完全等權的曝險對照。', '',
             '用途是檢驗風險層，正式權重與 tier 不變。新設計的快照重播不是其 OOS；全部方案與成本均列示。', '',
             '初始資金 1；前日確認的真強名單於隔日開盤等權調整，計算漂移、現金、買賣分項成本。',
             '買費 0.1425%、賣費 0.4425%，另列單邊滑價 0／10bp；此為專案既有成本假設。',
             '使用正規化報酬單位與期間內事件法，並非實體股數／現金股利結算。每日收盤估值，期末不強制賣出。',
             '官方停牌鎖住持倉，沿用最後實價；復牌跳空一次認列。未經官方證明的缺價直接停止。',
             '沿用舊市場 regime，不搜尋新門檻。現金目標遇停牌可能仍有曝險。', '',
             '累積報酬／最大回撤只是已觀察模型路徑，沒有未來信賴區間；日均與差異用完整日曆配對 HAC。',
             '主 lag=4，另列 lag=10／20。n/(lag+1) 是保守治理尺度、非量得獨立樣本；各方案不是獨立市場樣本。', '']
    recent = report['datasets']['frozen_replay']['cases'][str(cfg['primary_slippage_bps'])]
    if recent['summaries']['FULL']['n_days']:
        count = recent['summaries']['FULL']['n_days']
        lines += ['## 現在能回答的問題', '',
                  f'近期首次正式訊號重播共 {count} 個資金日；新資金設計仍是歷史探索。',
                  '少賠與擇時增量必須分開看。以下比較使用事後平均目標曝險相同的固定方案，只供機械拆解：', '']
        for arm in cfg['matched_target_diagnostics']:
            stat = recent['paired'][arm + '_minus_MATCH_' + arm]['all'][lag]
            if stat:
                lines += [f"- {arm} 減 MATCH_{arm}：{sci.fmt(stat)} pp／日；n={stat['n_days']}，"
                          f"n/(lag+1)={stat['eff_obs']:.2f}（啟發式），{stat['episodes']} 個連續段。"]
        lines += ['', '須結合誤差、所有成本／分段及新登錄前瞻判讀，不能以少賠直接認定旗標具有擇時能力。', '']
    for name, dataset in report['datasets'].items():
        lines += ['## ' + dataset['label'], '', f"訊號 {len(dataset['signal_dates'])} 日。", '']
        for slip, case in dataset['cases'].items():
            lines += [f'### 單邊滑價 {slip} bp', '',
                      '|方案|日數|累積 %（路徑）|最大回撤 %（路徑）|日均 pp ±HAC SE (t)|n/5／連續段|平均開盤曝險|雙向換手合計|成本／初始資金 pp|停牌持股日／未成交股日|',
                      '|---|---:|---:|---:|---|---|---:|---:|---:|---:|']
            for arm, s in case['summaries'].items():
                if not s['n_days']:
                    lines += [f'|{arm}|0|—|—|SE 不可估|0／0|—|—|—|—|']
                    continue
                stat = s['daily'][lag]
                lines += [f"|{arm}|{s['n_days']}|{s['cumulative_return_pp']:+.3f}|{s['max_drawdown_pp']:.3f}|"
                          f"{sci.fmt(stat)}|{stat['eff_obs']:.2f}／{stat['episodes']}|{s['mean_open_exposure']:.3f}|"
                          f"{s['sum_turnover_two_way']:.2f}|{s['cost_initial_nav_pp']:.3f}|"
                          f"{s['stale_holding_stock_days']}／{s['blocked_order_stock_days']}|"]
            lines += ['', '配對日報酬差（左方案減右方案，pp／日）：', '',
                      '|比較|日別|lag|差異 ±SE (t)|日數|n/(lag+1)|連續段|', '|---|---|---:|---|---:|---:|---:|']
            for pair, groups in case['paired'].items():
                for group, stats in groups.items():
                    for l, stat in stats.items():
                        if stat:
                            lines += [f"|{pair}|{group}|{l}|{sci.fmt(stat)}|{stat['n_days']}|{stat['eff_obs']:.2f}|{stat['episodes']}|"]
            lines += ['']
    lines += ['## 推論邊界', '',
              'FULL 上漲／下跌日是事後分桶，只用來揭露錯過反彈與避跌代價。MATCH 是事後平均「目標」曝險，',
              '不是可事先交易的策略，也不是精確匹配實際曝險。不能只憑比滿倉少賠宣稱擇時有效。', '',
              '歷史母體存活／修訂偏誤、看過行情才設計、單段壓力行情、停牌估值、漲跌停與容量均限制解讀。',
              '前瞻固定檢視 10／20／40 日，保留全部方案及成本；僅分配下一輪研究資源，不自動採用風控。', '',
              '完整現金／持倉／成交／估值來源在 `portfolio_lab_paths.json.gz`；精簡統計在 `portfolio_lab.json`。',
              '獨立 Decimal 價格與分段線性資金重算結果在 `portfolio_lab_acceptance.json`。', '']
    if 'environment' in report:
        env = report['environment']
        lines += [f"執行環境：Python {env['python'].split()[0]}，{env['platform']}；"
                  f"utf8_mode={env['utf8_mode']}，PYTHONUTF8={env['PYTHONUTF8']}，"
                  f"PYTHONIOENCODING={env['PYTHONIOENCODING']}。", '']
    return '\n'.join(lines)


def validate_output_paths(db, out_dir, reviews_dir):
    db_path = Path(db).resolve()
    for target in (Path(out_dir).resolve(), Path(reviews_dir).resolve()):
        if target == db_path or target in db_path.parents:
            raise ValueError('output may not contain database')
        for protected in ('data', 'archive', 'config', 'scripts', 'tests'):
            base = (ROOT / protected).resolve()
            if target == base or base in target.parents:
                raise ValueError('output may not overwrite protected inputs')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--db', type=Path, default=ROOT / 'data/findmind.db')
    parser.add_argument('--as-of', help='outcome cutoff, not an old DB vintage')
    parser.add_argument('--out-dir', type=Path, default=ROOT / 'reports')
    parser.add_argument('--reviews-dir', type=Path, default=ROOT / 'reports/portfolio_reviews')
    parser.add_argument('--registry-dir', type=Path, default=REGISTRY_DIR)
    parser.add_argument('--register', action='store_true')
    args = parser.parse_args()
    cfg = load_config()
    if args.register:
        receipt = register(cfg, registry_dir=args.registry_dir)
        print(f"registered {receipt['protocol']} at {receipt['registered_at']}")
        return
    fingerprint = check_registration(cfg, args.registry_dir)
    validate_output_paths(args.db, args.out_dir, args.reviews_dir)
    before = hashlib.sha256(args.db.read_bytes()).hexdigest()
    with closing(db_ro.connect(args.db)) as con:
        report = analyze(con, cfg, fingerprint, args.as_of)
    if hashlib.sha256(args.db.read_bytes()).hexdigest() != before:
        raise RuntimeError('database changed during portfolio analysis')
    report['db_sha256'] = before
    report['environment'] = {'python': sys.version, 'platform': platform.platform(),
                             'utf8_mode': sys.flags.utf8_mode,
                             'PYTHONUTF8': os.environ.get('PYTHONUTF8'),
                             'PYTHONIOENCODING': os.environ.get('PYTHONIOENCODING')}
    freeze_reviews(args.reviews_dir, report)
    args.out_dir.mkdir(parents=True, exist_ok=True)
    payload = gzip.compress(canonical(report), mtime=0)
    (args.out_dir / 'portfolio_lab_paths.json.gz').write_bytes(payload)
    compact = compact_report(report)
    compact['path_artifact_sha256'] = hashlib.sha256(payload).hexdigest()
    (args.out_dir / 'portfolio_lab.json').write_bytes(canonical(compact))
    (args.out_dir / 'portfolio_lab.md').write_bytes(render_markdown(report).encode('utf-8'))
    (args.out_dir / 'allocation_research.md').write_bytes(allocation.render_markdown(report).encode('utf-8'))
    count = report['datasets']['forward']['cases'][str(cfg['primary_slippage_bps'])]['summaries']['FULL']['n_days']
    print(f"{cfg['protocol']}: as_of={report['as_of']}, forward_days={count}; DB unchanged")


if __name__ == '__main__':
    main()
