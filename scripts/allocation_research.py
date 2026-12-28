"""Allocation-update research within a separately registered risk round.

All roster/cost/fraction choices come from portfolio_research config. Equal and
mixed portfolios retain the same selected names and target exposure. Realized
weights and concentration differ, so gross performance is separately shown.
"""
import statistics

import portfolio_engine as engine
import stats_ci as sci


def pack(series, calendar, cfg):
    dates = sorted(series)
    output = {}
    for lag in cfg['hac_lags']:
        result = sci.summarize([round(series[d], cfg['allocation_statistic_decimals']) for d in dates], lag + 1,
                              dates_used=dates, all_dates=calendar)
        if result is not None:
            result['exploratory_t_threshold'] = sci.t_threshold(result['eff_obs'])
        output[str(lag)] = result
    return output


def diagnostics(path):
    output, previous = {}, set()
    for row in path:
        nav, holdings = row['nav'], row['holdings']
        equity = sum(holdings.values())
        selected = set(row['signal']['ids'])
        output[row['date']] = {
            'return_pp': row['return_pp'], 'fee_rate_pp': row['cost'] / row['pre_nav'] * 100,
            'turnover_two_way': row['turnover'],
            'max_stock_weight_nav_pp': max(holdings.values(), default=0) / nav * 100,
            'equity_hhi': sum((v / equity) ** 2 for v in holdings.values()) if equity else None,
            'open_exposure': row['open_exposure'],
            'names_added': len(selected - previous), 'names_removed': len(previous - selected)}
        previous = selected
    return output


def paired(profiles, calendar, cfg):
    reference = cfg['allocation_reference']
    target = profiles[reference]['paths']
    output = {}
    for profile, data in profiles.items():
        if profile == reference:
            continue
        output[profile] = {}
        for arm, path in data['paths'].items():
            left, right = diagnostics(path), diagnostics(target[arm])
            if set(left) != set(right):
                raise ValueError('allocation paired calendars differ')
            daily = {key: {d: round(left[d][key] - right[d][key], cfg['allocation_statistic_decimals']) for d in left
                           if left[d][key] is not None and right[d][key] is not None}
                     for key in ('return_pp', 'fee_rate_pp', 'turnover_two_way', 'max_stock_weight_nav_pp',
                                 'equity_hhi', 'names_added', 'names_removed')}
            output[profile][arm] = {'daily': daily,
                                    'summary': {k: pack(v, calendar, cfg) for k, v in daily.items()},
                                    'max_open_exposure_gap': max((abs(left[d]['open_exposure'] - right[d]['open_exposure'])
                                                                  for d in left), default=0)}
    return output


def case_diagnostics(paths, calendar, cfg, path_summary):
    profiles = {}
    for profile, arms in paths.items():
        summary = {}
        for arm, path in arms.items():
            rows = diagnostics(path)
            concentration = {}
            for key in ('max_stock_weight_nav_pp', 'equity_hhi'):
                values = [r[key] for r in rows.values() if r[key] is not None]
                concentration[key] = {'n_days': len(values),
                                      'mean': statistics.mean(values) if values else None,
                                      'max': max(values) if values else None,
                                      'min': min(values) if values else None}
            summary[arm] = {**path_summary(path, calendar, cfg),
                            'daily': pack({r['date']: r['return_pp'] for r in path}, calendar, cfg),
                            'fee_rate_pp': pack({d: r['fee_rate_pp'] for d, r in rows.items()}, calendar, cfg),
                            'concentration_path': concentration}
        profiles[profile] = {'paths': arms, 'summaries': summary}
    return {'profiles': profiles, 'paired': paired(profiles, calendar, cfg)}


def attribution(cases, calendar, cfg):
    """Daily net difference = frictionless difference + cost/path interaction.

    This is an identity between model counterfactuals, not a causal estimate or
    cumulative fees subtracted from a common gross path. Costs can alter weights.
    """
    zero = cases[cfg['allocation_zero_cost_diagnostic']]['paired']
    output = {}
    for scenario in cfg['allocation_cost_scenarios']:
        if scenario['id'] == cfg['allocation_zero_cost_diagnostic']:
            continue
        output[scenario['id']] = {}
        for profile, arms in cases[scenario['id']]['paired'].items():
            output[scenario['id']][profile] = {}
            for arm, values in arms.items():
                net = values['daily']['return_pp']
                gross = zero[profile][arm]['daily']['return_pp']
                if set(net) != set(gross):
                    raise ValueError('allocation counterfactual dates differ')
                interaction = {d: net[d] - gross[d] for d in net}
                output[scenario['id']][profile][arm] = {
                    'net_delta_pp': pack(net, calendar, cfg), 'frictionless_delta_pp': pack(gross, calendar, cfg),
                    'cost_and_path_interaction_pp': pack(interaction, calendar, cfg),
                    'interaction_daily': interaction,
                    'max_identity_residual': max((abs(net[d] - gross[d] - interaction[d]) for d in net), default=0)}
    return output


def analyze(calendar, signals, outcomes, exclusions, cfg, exposure_cases, path_summary):
    cases = {}
    for scenario in cfg['allocation_cost_scenarios']:
        profiles = {}
        buy = cfg['buy_fee'] * scenario['fee_multiplier'] + scenario['slippage_bps'] / 10000
        sell = cfg['sell_fee'] * scenario['fee_multiplier'] + scenario['slippage_bps'] / 10000
        for profile in cfg['allocation_profiles']:
            arms = {}
            for arm in cfg['arms']:
                if (profile['fraction'] == 1 and scenario['fee_multiplier'] == 1
                        and str(scenario['slippage_bps']) in exposure_cases):
                    arms[arm['id']] = exposure_cases[str(scenario['slippage_bps'])]['paths'][arm['id']]
                else:
                    schedule = {d: arm['correction' if s['regime'] else 'normal'] for d, s in signals.items()}
                    arms[arm['id']] = engine.simulate(calendar, signals, outcomes, exclusions, schedule, buy, sell,
                                                      allocation_fraction=profile['fraction'])
            profiles[profile['id']] = arms
        cases[scenario['id']] = case_diagnostics(profiles, calendar, cfg, path_summary)
    return {'cases': cases, 'attribution': attribution(cases, calendar, cfg),
            'interpretation': 'paired model paths; configuration changes affect gross weights as well as costs'}


def fixed_looks(allocation, calendar, cfg, path_summary):
    primary = allocation['cases'][cfg['allocation_primary_cost']]['profiles'][cfg['allocation_reference']]['paths']['FULL']
    output = []
    for n in cfg['looks']:
        ready = len(primary) >= n
        cases = {}
        if ready:
            for spec in cfg['allocation_cost_scenarios']:
                if not spec['prospective']:
                    continue
                source = allocation['cases'][spec['id']]
                paths = {p: {a: path[:n] for a, path in data['paths'].items()} for p, data in source['profiles'].items()}
                cases[spec['id']] = case_diagnostics(paths, calendar, cfg, path_summary)
        output.append({'n': n, 'ready': ready, 'remaining': max(0, n - len(primary)), 'cases': cases,
                       'action': 'research_review_only' if ready else 'collect'})
    return output


def compact(allocation):
    output = {**allocation, 'cases': {}}
    for scenario, case in allocation['cases'].items():
        output['cases'][scenario] = {**case, 'profiles': {
            p: {k: v for k, v in data.items() if k != 'paths'} for p, data in case['profiles'].items()}}
    return output


def render_markdown(report):
    cfg, lines = report['config'], ['# 配置更新與費用拆解實驗', '']
    lag = str(cfg['primary_hac_lag'])
    lines += [f"資料迄日 {report['as_of']}；版本 `{report['protocol']}`；登錄 {cfg['registered_at']}。", '',
              '固定同一前日真強名單與曝險目標，比較每日完全等權與保留部分既有持倉權重的更新。',
              '舊版本與來源逐位元組封存在 `portfolio_rounds/`；本輪未將歷史重播算成新前瞻。', '',
              '## 配置與成本契約', '',
              '|配置|等權比例 λ|規則|', '|---|---:|---|']
    for p in cfg['allocation_profiles']:
        lines += [f"|{p['id']} · {p['label']}|{p['fraction']:.2f}|既有仍入選的可配置持股權重 × (1−λ) ＋ 全名單等權 × λ|"]
    lines += ['', '第一次進場或沒有延續持股時兩者都等權；離開名單者賣出，新名單在可成交且有股權預算時全數納入。',
              '既有持股僅取仍入選者，重新正規化；不把留給退出股的權重直接帶入新名單。',
              '非交易鎖倉先占用曝險預算；不能買入者的份額留現金，不重配給其他股票。',
              '曝險「目標」相同；停牌或無法買入時，實際曝險可能不同，須連同已達曝險判讀。',
              '配置改變同時影響股票權重與集中度，不能把淨績效差全部當成省費。', '',
              '標準成本沿用買費 0.1425%、賣費 0.4425%，另列單邊滑價 0／10bp。',
              'ZERO_FRICTION 同時移除買賣費與滑價，僅是不可實際交易的反事實診斷，不進前瞻固定帳本。',
              '淨日差＝零摩擦日差＋成本與路徑交互差。它是兩組模型的恆等拆解，不是因果或純費用估計。',
              f"配置報告的日統計輸入先固定到小數 {cfg['allocation_statistic_decimals']} 位，防止純浮點尾差產生虛假 t；原始帳務與來源端點完整保存。",
              '累計費用／初始 NAV 是已付金額尺度，並非無成本路徑相減的複利拖累；日費率另以當日交易前 NAV 正規化。', '',
              f"配對日序列主 HAC lag={cfg['primary_hac_lag']}，全部 lag={cfg['hac_lags']}；n/(lag+1) 是啟發式，非量得獨立觀測。",
              '每日各方案共用同一行情；不同成本、配置、曝險不能當更多獨立市場樣本。',
              't 依既有分級探索門檻判讀，不能固定套 1.96；分級不保證多重／序列誤判率。',
              '累積報酬與最大回撤只是已觀察模型路徑值，沒有可用的未來信賴區間。', '']
    def scale(stat):
        return (f"{stat['n_days']}／{stat['eff_obs']:.2f}／{stat['episodes']}／{stat['exploratory_t_threshold']:.1f}"
                if stat else '0／0／0／—')
    for name, dataset in report['datasets'].items():
        data = dataset['allocation']
        lines += ['## ' + dataset['label'], '',
                  f"訊號 {len(dataset['signal_dates'])} 日。下表左為配置更新版，右為 {cfg['allocation_reference']}。", '',
                  '|成本|配置|曝險|淨日差 pp ±SE (t)|零摩擦日差 pp ±SE (t)|成本／路徑交互 pp ±SE (t)|日費率差 pp ±SE (t)|日數／n尺度／段／探索門檻|',
                  '|---|---|---|---|---|---|---|---|']
        for scenario, profiles in data['attribution'].items():
            for profile, arms in profiles.items():
                for arm, parts in arms.items():
                    fees = data['cases'][scenario]['paired'][profile][arm]['summary']['fee_rate_pp'][lag]
                    stat = parts['net_delta_pp'][lag]
                    lines += [f"|{scenario}|{profile}|{arm}|{sci.fmt(stat)}|"
                              f"{sci.fmt(parts['frictionless_delta_pp'][lag])}|"
                              f"{sci.fmt(parts['cost_and_path_interaction_pp'][lag])}|{sci.fmt(fees)}|{scale(stat)}|"]
        lines += ['', '### 全部路徑與配置風險', '',
                  '|成本|配置|曝險|日數|累積 % 路徑|最大回撤 % 路徑|日均 pp ±SE (t)|平均開盤曝險|雙向換手合計|累計費用／初始 NAV pp|單股權重平均／最高 % 路徑|',
                  '|---|---|---|---:|---:|---:|---|---:|---:|---:|---|']
        for scenario, case in data['cases'].items():
            for profile, detail in case['profiles'].items():
                for arm, s in detail['summaries'].items():
                    if not s['n_days']:
                        lines += [f'|{scenario}|{profile}|{arm}|0|—|—|SE 不可估|—|—|—|—|']
                    else:
                        c = s['concentration_path']['max_stock_weight_nav_pp']
                        lines += [f"|{scenario}|{profile}|{arm}|{s['n_days']}|{s['cumulative_return_pp']:+.3f}|"
                                  f"{s['max_drawdown_pp']:.3f}|{sci.fmt(s['daily'][lag])}|{s['mean_open_exposure']:.3f}|"
                                  f"{s['sum_turnover_two_way']:.2f}|{s['cost_initial_nav_pp']:.3f}|"
                                  f"{c['mean']:.3f}／{c['max']:.3f}|"]
        lines += ['', '### 全部配對分量與 lag 敏感度', '',
                  '差異均為配置更新版減完全等權。費率／換手差為負表示減少；集中度差為正表示更集中。',
                  'equity_hhi 只在兩者有股票部位時估計，現金不冒充充分分散。名單新增／移除只描述選擇，與實際金額換手分開。', '',
                  '|成本|配置|曝險|分量|lag|差異 ±SE (t)|日數／n尺度／段／探索門檻|', '|---|---|---|---|---:|---|---|']
        for scenario, case in data['cases'].items():
            for profile, arms in case['paired'].items():
                for arm, metrics in arms.items():
                    for metric, stats in metrics['summary'].items():
                        for l, stat in stats.items():
                            lines += [f"|{scenario}|{profile}|{arm}|{metric}|{l}|{sci.fmt(stat)}|{scale(stat)}|"]
        lines += ['']
    lines += ['## 檢視與推論', '',
              '前瞻首 10／20／40 日保留全部曝險、配置與標準成本，僅分配下一輪研究，不自動採用。',
              '現行母體／修訂／設計偏誤、單段行情、開盤成交假設、漲跌停與容量限制仍在。',
              '停牌沿用最後實價可能低估波動與回撤，未成交股日及鎖倉股日保留在完整統計。',
              '使用正規化參考價報酬單位，非實體股數／股利帳務；期末持股不強制賣出，未含日後出場費用。',
              '完整原始估值、現金與買賣在 `portfolio_lab_paths.json.gz`，所有統計在 `portfolio_lab.json`，',
              '獨立 Decimal／分段線性核對在 `portfolio_lab_acceptance.json`。', '']
    if 'environment' in report:
        env = report['environment']
        lines += [f"環境：Python {env['python'].split()[0]}／{env['platform']}；utf8_mode={env['utf8_mode']}，"
                  f"PYTHONUTF8={env['PYTHONUTF8']}，PYTHONIOENCODING={env['PYTHONIOENCODING']}。", '']
    return '\n'.join(lines)
