"""Independently audit window-event returns and real DB-vintage invariance.

Read-only for both databases; the optional baseline can be restored from a Git
commit into tmp. Output is a numerical acceptance receipt, not alpha evidence.
"""
import argparse
from decimal import Decimal, localcontext
import hashlib
import json
from pathlib import Path
import platform
import sys

import db_ro
from event_returns import EventReturns, METHOD

ROOT=Path(__file__).resolve().parents[1]


def load_independent(con):
    prices={(d,s):str(v) for d,s,v in con.execute('SELECT date,stock_id,open FROM price')
            if v is not None and v>0}
    events={}
    for table,field in (('dividend_result','reference_price'),('split_event','after_price')):
        for s,d,a,b in con.execute(f'SELECT stock_id,date,before_price,{field} FROM {table}'):
            events.setdefault(s,[]).append((d,str(a),str(b)))
    return prices,events


def independent_return(prices,events,s,entry,exit):
    if (entry,s) not in prices or (exit,s) not in prices:
        return None
    with localcontext() as context:
        context.prec=60
        value=Decimal(prices[exit,s])/Decimal(prices[entry,s])
        for d,a,b in events.get(s,[]):
            if entry<d<=exit:
                value=value*Decimal(a)/Decimal(b)
        return float(value-1)


def audit(con, baseline=None):
    prices=EventReturns.from_connection(con)
    raw,events=load_independent(con)
    calendar=[r[0] for r in con.execute('SELECT date FROM market ORDER BY date')]
    ids=[r[0] for r in con.execute('SELECT stock_id FROM universe ORDER BY stock_id')]
    comparisons=stable=changed=missing=0
    max_error=0.0
    old=None
    old_days=set()
    if baseline is not None:
        old=EventReturns.from_connection(baseline)
        old_days={r[0] for r in baseline.execute('SELECT date FROM market')}
    for horizon in (1,3,5,10):
        for index,entry in enumerate(calendar[:-horizon]):
            exit=calendar[index+horizon]
            for s in ids:
                actual=prices.between(s,entry,exit)
                expected=independent_return(raw,events,s,entry,exit)
                if actual is None or expected is None:
                    assert actual is expected
                    missing+=1
                    continue
                error=abs(actual-expected)
                assert error<1e-13,(entry,exit,s,actual,expected)
                max_error=max(max_error,error)
                comparisons+=1
                if old is not None and entry in old_days and exit in old_days:
                    if prices.receipt([s],entry,exit)==old.receipt([s],entry,exit):
                        assert actual==old.between(s,entry,exit),(s,entry,exit)
                        stable+=1
                    else:
                        changed+=1
    return {'ok':True,'method':METHOD,'independent_comparisons':comparisons,
            'max_absolute_error':max_error,'missing_endpoint_windows':missing,
            'identical_window_inputs_exactly_invariant':stable,'revised_window_inputs':changed,
            'scope':'Raw-open returns H1/3/5/10, Decimal independent oracle; identical raw endpoints/window events must give bit-identical returns across DB vintages',
            'db_query_only':con.execute('PRAGMA query_only').fetchone()[0]}


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--db',type=Path,default=ROOT/'data/findmind.db')
    ap.add_argument('--baseline-db',type=Path)
    ap.add_argument('--out',type=Path,required=True)
    args=ap.parse_args()
    forbidden=[args.db.resolve(),(ROOT/'archive').resolve(),(ROOT/'data').resolve(),
               (ROOT/'scripts').resolve(),(ROOT/'config').resolve()]
    if args.baseline_db:
        forbidden.append(args.baseline_db.resolve())
    if any(p==args.out.resolve() or p in args.out.resolve().parents for p in forbidden):
        ap.error('output cannot overwrite source inputs or protected paths')
    paths=[args.db]+([args.baseline_db] if args.baseline_db else [])
    before={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    with db_ro.connect(args.db) as con:
        if args.baseline_db:
            with db_ro.connect(args.baseline_db) as baseline:
                result=audit(con,baseline)
        else:
            result=audit(con)
    assert before=={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    result.update(inputs=before,dbs_unchanged=True,python=sys.version,platform=platform.platform(),
                  utf8_mode=sys.flags.utf8_mode,source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_bytes((json.dumps(result,ensure_ascii=False,indent=2)+'\n').encode('utf-8'))
    print(json.dumps(result,ensure_ascii=True))


if __name__=='__main__':
    main()
