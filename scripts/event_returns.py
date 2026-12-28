"""Stable endpoint returns from raw prices and events INSIDE the holding window.

The scanner's backward-adjustment convention is retained: price_after /
price_before divided by the reference/before ratios of intervening events.
Future events never rescale past endpoints. Fractions retain source decimals
until one final float conversion; rounded display-adjusted prices are not used.
"""
from collections import defaultdict
from fractions import Fraction
import math

METHOD = 'window-events-v1-20261107'


def _number(value):
    if value is None:
        return None
    if not math.isfinite(value) or value <= 0:
        return None
    return Fraction(str(value))


class EventReturns:
    def __init__(self, prices, events=()):
        """prices[(date,stock)]={open,close}; events=(stock,date,kind,before,after)."""
        self.prices = {key: dict(row) for key, row in prices.items()}
        self.events = defaultdict(list)
        self._cache = {}
        seen = set()
        for sid, day, kind, before, after in events:
            key = (sid, day, kind)
            if key in seen:
                raise ValueError('duplicate event identity')
            seen.add(key)
            a, b = _number(before), _number(after)
            if a is None or b is None:
                raise ValueError('event prices must be finite and positive')
            ratio = b / a
            if kind not in ('dividend', 'split'):
                raise ValueError('unknown event kind')
            low, high = ((Fraction('0.05'), Fraction(20)) if kind == 'split'
                         else (Fraction(0), Fraction('1.02')))
            if not low <= ratio <= high:
                raise ValueError('event adjustment ratio outside source contract')
            self.events[sid].append((day, kind, before, after))
        for items in self.events.values():
            items.sort()

    @classmethod
    def from_connection(cls, con, as_of=None):
        clause, params = (' WHERE date<=?', (as_of,)) if as_of else ('', ())
        prices = {(r['date'], r['stock_id']): {'open': r['open'], 'close': r['close']}
                  for r in con.execute('SELECT date,stock_id,open,close FROM price'+clause, params)}
        events = []
        for table, kind, after in (('dividend_result','dividend','reference_price'),
                                   ('split_event','split','after_price')):
            for row in con.execute(f'SELECT stock_id,date,before_price,{after} FROM {table}'+clause, params):
                events.append(tuple(row[:2])+(kind,)+tuple(row[2:]))
        return cls(prices, events)

    @classmethod
    def from_open_map(cls, prices):
        """Explicit no-event fixture adapter; production loads both event tables."""
        return cls({key:{'open':value,'close':value} for key,value in prices.items()})

    def between(self, sid, entry, exit, *, entry_field='open', exit_field='open'):
        if exit < entry:
            raise ValueError('exit precedes entry')
        if entry_field not in ('open','close') or exit_field not in ('open','close'):
            raise ValueError('only open and close endpoints are supported')
        key = (sid, entry, exit, entry_field, exit_field)
        if key in self._cache:
            return self._cache[key]
        a = _number(self.prices.get((entry,sid),{}).get(entry_field))
        b = _number(self.prices.get((exit,sid),{}).get(exit_field))
        if a is None or b is None:
            return None
        ratio = b / a
        for day, _kind, before, after in self.events.get(sid, ()):
            if entry < day <= exit:
                ratio *= Fraction(str(before)) / Fraction(str(after))
        result = float(ratio - 1)
        self._cache[key] = result
        return result

    def receipt(self, stock_ids, entry, exit):
        """Canonicalizable raw inputs; no events after exit or unrelated stocks."""
        stock_ids = sorted(set(stock_ids))
        return {'method': METHOD, 'entry':entry, 'exit':exit,
                'prices': [{'stock_id':s,'entry_open':self.prices.get((entry,s),{}).get('open'),
                            'exit_open':self.prices.get((exit,s),{}).get('open')} for s in stock_ids],
                'events': [{'stock_id':s,'date':day,'kind':kind,'before':before,'after':after}
                           for s in stock_ids for day,kind,before,after in self.events.get(s,())
                           if entry < day <= exit]}
