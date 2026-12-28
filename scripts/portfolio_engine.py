"""Self-financing fractional return-unit portfolios, using previous-day signals.

Values follow the project's reference-price event-return convention. These are
normalized return units, not physical shares or a cash-dividend settlement model.
Only verified official non-trading states permit a carried (stale) valuation.
"""
import math


def _positive(value):
    return isinstance(value, (int, float)) and math.isfinite(value) and value > 0


def rebalance(values, locked, selected, tradable, exposure, buy_rate, sell_rate, cash,
              *, allocation_fraction=1.0):
    """Solve post-cost NAV before sizing buys: T + fees(T) = pre-trade NAV.

    Locked holdings consume the equity budget first. A selected name that cannot
    trade still counts in the allocation denominator; its allocation stays cash.
    """
    if not 0 <= exposure <= 1 or not all(0 <= r < 1 for r in (buy_rate, sell_rate)):
        raise ValueError('invalid exposure or costs')
    if not 0 < allocation_fraction <= 1:
        raise ValueError('allocation fraction must be in (0,1]')
    if cash < -1e-12 or any(not _positive(v) for v in values.values()):
        raise ValueError('invalid starting portfolio')
    total = cash + sum(values[s] for s in sorted(values))
    if not _positive(total):
        raise ValueError('non-positive NAV')
    locked = set(locked)
    selected = set(selected)
    tradable = set(tradable)
    if locked - values.keys() or locked & tradable:
        raise ValueError('invalid locked holding set')
    if set(values) - locked - tradable:
        raise ValueError('unclassified held asset')
    fixed = sum(values[s] for s in sorted(locked))
    names = selected - locked
    count = len(names)
    liquid = sorted((set(values) | selected) & tradable)
    retained = sum(values.get(s, 0.0) for s in sorted(names))
    weights = {s: ((1 - allocation_fraction) * values.get(s, 0.0) / retained
                   + allocation_fraction / count) if retained else 1 / count
               for s in sorted(names)}

    def targets(nav):
        budget = max(exposure * nav - fixed, 0.0)
        if allocation_fraction == 1:
            # Preserve the original equal-weight arithmetic exactly.
            each = budget / count if count else 0.0
            return {s: each if s in names else 0.0 for s in liquid}
        return {s: budget * weights[s] if s in names else 0.0 for s in liquid}

    def cost(target):
        return sum((buy_rate if v >= values.get(s, 0.0) else sell_rate)
                   * abs(v - values.get(s, 0.0)) for s, v in target.items())

    low, high = 0.0, total
    for _ in range(80):
        mid = (low + high) / 2
        if mid + cost(targets(mid)) > total:
            high = mid
        else:
            low = mid
    target = targets((low + high) / 2)
    trades = []
    for sid, value in target.items():
        change = value - values.get(sid, 0.0)
        if change:
            trades.append({'stock_id': sid, 'side': 'buy' if change > 0 else 'sell',
                           'notional': abs(change),
                           'cost': abs(change) * (buy_rate if change > 0 else sell_rate)})
    fee = sum(t['cost'] for t in trades)
    post = total - fee
    holdings = {s: values[s] for s in sorted(locked)}
    holdings.update({s: v for s, v in target.items() if v > 0})
    equity = sum(holdings[s] for s in sorted(holdings))
    remaining = post - equity
    residual = cash + sum(t['notional'] * (1 if t['side'] == 'sell' else -1)
                          - t['cost'] for t in trades) - remaining
    if remaining < -1e-12 or abs(residual) > 1e-11 * total:
        raise ValueError('self-financing constraint violated')
    blocked_budget = max(exposure * post - fixed, 0.0)
    blocked = sorted(names - tradable) if blocked_budget > 0 else []
    return {'holdings': holdings, 'cash': max(remaining, 0.0), 'pre_nav': total,
            'post_nav': post, 'cost': fee, 'trades': trades, 'blocked_orders': blocked,
            'conservation_error': residual,
            'open_exposure': equity / post,
            'turnover': sum(t['notional'] for t in trades) / total}


def simulate(calendar, signals, outcomes, exclusions, exposures, buy_rate, sell_rate,
             *, allocation_fraction=1.0):
    """Close-NAV daily paths. Decision d may first trade at open(d+1).

    Missing signal days or unexplained endpoint gaps stop the entire study.
    Official suspension marks remain at the last actual quote; the resumption
    gap (including any intervening event) is booked once when trading resumes.
    """
    if calendar != sorted(set(calendar)):
        raise ValueError('calendar must be chronological and unique')
    positions = {d: i for i, d in enumerate(calendar)}
    if set(signals) - positions.keys():
        raise ValueError('signal date outside calendar')
    if not signals:
        return []
    start = min(positions[d] for d in signals) + 1
    stop = min(max(positions[d] for d in signals) + 1, len(calendar) - 1)
    cash, previous_nav = 1.0, 1.0
    holdings, anchors, records = {}, {}, []
    for pos in range(start, stop + 1):
        day, signal_day = calendar[pos], calendar[pos - 1]
        if signal_day not in signals or signal_day not in exposures:
            raise ValueError(f'missing prior-day signal: {signal_day}')
        signal = signals[signal_day]
        selected = set(signal['ids'])
        union = sorted(set(holdings) | selected)
        official = exclusions.get(day, {})
        tradable, locked, unavailable = set(), set(), set()
        input_prices = []
        for sid in union:
            quote = outcomes.prices.get((day, sid), {})
            good = all(_positive(quote.get(field)) for field in ('open', 'close'))
            if sid in official:
                if good or any(quote.get(k) is not None for k in ('open', 'close')):
                    raise ValueError(f'non-trading evidence conflicts with quote: {day}/{sid}')
                unavailable.add(sid)
                if sid in holdings:
                    locked.add(sid)
            elif good:
                tradable.add(sid)
            else:
                raise ValueError(f'unexplained missing quote: {day}/{sid}')
            input_prices.append({'stock_id': sid, 'open': quote.get('open'),
                                 'close': quote.get('close'), 'exclusion': official.get(sid)})
        marks = []
        for sid in sorted(holdings):
            if sid in locked:
                continue
            anchor_day, anchor_field = anchors[sid]
            ret = outcomes.between(sid, anchor_day, day,
                                   entry_field=anchor_field, exit_field='open')
            if ret is None or not math.isfinite(ret) or ret <= -1:
                raise ValueError(f'missing holding mark: {day}/{sid}')
            marks.append({'stock_id': sid, 'entry': anchor_day, 'entry_field': anchor_field,
                          'entry_price': outcomes.prices[anchor_day, sid][anchor_field],
                          'exit_price': outcomes.prices[day, sid]['open'],
                          'events': outcomes.receipt([sid], anchor_day, day)['events']})
            holdings[sid] *= 1 + ret
        trade = rebalance(holdings, locked, selected, tradable, exposures[signal_day],
                          buy_rate, sell_rate, cash, allocation_fraction=allocation_fraction)
        cash, holdings = trade['cash'], trade['holdings']
        anchors = {sid: anchors[sid] if sid in locked else (day, 'open') for sid in holdings}
        for sid in sorted(holdings):
            if sid in locked:
                continue
            ret = outcomes.between(sid, day, day, entry_field='open', exit_field='close')
            if ret is None or not math.isfinite(ret) or ret <= -1:
                raise ValueError(f'missing intraday mark: {day}/{sid}')
            holdings[sid] *= 1 + ret
            anchors[sid] = (day, 'close')
        equity = sum(holdings[s] for s in sorted(holdings))
        nav = cash + equity
        if not _positive(nav):
            raise ValueError('non-positive closing NAV')
        records.append({'date': day, 'signal_date': signal_day,
                        'allocation_fraction': allocation_fraction,
                        'signal': signal, 'target_exposure': exposures[signal_day],
                        'nav': nav, 'return_pp': (nav / previous_nav - 1) * 100,
                        'cash': cash, 'holdings': dict(sorted(holdings.items())),
                        'close_exposure': equity / nav,
                        'locked': sorted(locked), 'unavailable': sorted(unavailable),
                        'inputs': {'quotes': input_prices, 'overnight_marks': marks},
                        **{k: v for k, v in trade.items() if k not in ('cash', 'holdings')}})
        previous_nav = nav
    return records
