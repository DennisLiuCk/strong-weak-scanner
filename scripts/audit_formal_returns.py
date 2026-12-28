"""Independent Decimal oracle for all formal endpoint modes and DB vintages.

This checks calculation invariants, not statistical efficacy. All inputs are
opened with db_ro; source prices/events in unchanged windows must agree exactly.
"""
import argparse
from decimal import Decimal, localcontext
import hashlib
import json
from pathlib import Path
import platform
import sys

import db_ro
import event_returns as er
import hypotheses as hyp

ROOT=Path(__file__).resolve().parents[1]
PAIRS=(('open','open'),('close','close'),('close','open'))
HORIZONS=(1,3,5,10,20)


def independent_inputs(con):
    prices={(d,s):{'open':o,'close':c} for d,s,o,c in con.execute('SELECT date,stock_id,open,close FROM price')}
    events={}
    for table,kind,field in (('dividend_result','dividend','reference_price'),('split_event','split','after_price')):
        for s,d,a,b in con.execute(f'SELECT stock_id,date,before_price,{field} FROM {table}'):
            events.setdefault(s,[]).append((d,kind,a,b))
    for values in events.values(): values.sort()
    return prices,events


def inputs(prices,events,s,a,b,field_a,field_b):
    return (prices.get((a,s),{}).get(field_a),prices.get((b,s),{}).get(field_b),
            [row for row in events.get(s,[]) if a<row[0]<=b])


def decimal_return(receipt):
    a,b,events=receipt
    if a is None or b is None or a<=0 or b<=0: return None
    with localcontext() as ctx:
        ctx.prec=60
        result=Decimal(str(b))/Decimal(str(a))
        for _day,_kind,before,after in events:
            result=result*Decimal(str(before))/Decimal(str(after))
        return float(result-1)


def audit(con, baseline):
    current=er.EventReturns.from_connection(con)
    old=er.EventReturns.from_connection(baseline)
    raw,events=independent_inputs(con)
    old_raw,old_events=independent_inputs(baseline)
    days=[r[0] for r in con.execute('SELECT date FROM market ORDER BY date')]
    old_days={r[0] for r in baseline.execute('SELECT date FROM market')}
    ids=[r[0] for r in con.execute('SELECT stock_id FROM universe ORDER BY stock_id')]
    results={}
    for field_a,field_b in PAIRS:
        counts={'independent_comparisons':0,'exact_vintage_invariance':0,'missing':0,
                'revised_raw_inputs':0,'max_error':0.0}
        for h in HORIZONS:
            for index,a in enumerate(days[:-h]):
                b=days[index+h]
                for s in ids:
                    expected=decimal_return(inputs(raw,events,s,a,b,field_a,field_b))
                    actual=current.between(s,a,b,entry_field=field_a,exit_field=field_b)
                    if actual is None or expected is None:
                        assert actual is expected
                        counts['missing']+=1
                        continue
                    difference=abs(actual-expected)
                    assert difference<1e-13,(s,a,b,field_a,field_b,actual,expected)
                    counts['independent_comparisons']+=1
                    counts['max_error']=max(counts['max_error'],difference)
                    if a in old_days and b in old_days:
                        if inputs(raw,events,s,a,b,field_a,field_b)==inputs(old_raw,old_events,s,a,b,field_a,field_b):
                            assert actual==old.between(s,a,b,entry_field=field_a,exit_field=field_b)
                            counts['exact_vintage_invariance']+=1
                        else:
                            counts['revised_raw_inputs']+=1
        results[f'{field_a}->{field_b}']=counts
    assert all(hyp.legacy_spec_digest(h)==h['spec_sha'] for h in hyp.LEGACY_REGISTRY)
    assert hyp.spec_digest(hyp.REGISTRY[0])==hyp.REGISTRY[0]['spec_sha']
    return {'ok':True,'method':er.METHOD,'horizons':HORIZONS,'endpoint_modes':results,
            'hypothesis':hyp.REGISTRY[0]['id'],'hypothesis_spec':hyp.REGISTRY[0]['spec_sha'],
            'legacy_hypotheses_verified':[h['id'] for h in hyp.LEGACY_REGISTRY],
            'scope':'Decimal raw-price/window-event oracle; exact invariance conditional on identical raw inputs. Check counts are not market sample sizes.'}


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--db',type=Path,default=ROOT/'data/findmind.db')
    ap.add_argument('--baseline-db',type=Path,required=True)
    ap.add_argument('--out',type=Path,required=True)
    args=ap.parse_args()
    protected=[args.db.resolve(),args.baseline_db.resolve(),*(ROOT/n for n in ('data','archive','scripts','config'))]
    if any(p==args.out.resolve() or p in args.out.resolve().parents for p in protected):
        ap.error('output must not overwrite inputs or protected paths')
    before={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in (args.db,args.baseline_db)}
    with db_ro.connect(args.db) as con,db_ro.connect(args.baseline_db) as baseline:
        result=audit(con,baseline)
        result['db_query_only']=[con.execute('PRAGMA query_only').fetchone()[0],baseline.execute('PRAGMA query_only').fetchone()[0]]
    assert before=={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in (args.db,args.baseline_db)}
    result.update(inputs=before,dbs_unchanged=True,python=sys.version,platform=platform.platform(),utf8_mode=sys.flags.utf8_mode,
                  source_sha256_lf={name:hashlib.sha256((ROOT/name).read_text(encoding='utf-8').encode('utf-8')).hexdigest()
                                   for name in ('scripts/validate.py','scripts/validation_metrics.py','scripts/hypotheses.py',
                                                'scripts/validation_progress.py','scripts/strategy_review.py','scripts/event_returns.py',
                                                'scripts/audit_formal_returns.py')})
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_bytes((json.dumps(result,ensure_ascii=False,indent=2)+'\n').encode('utf-8'))
    print(json.dumps(result,ensure_ascii=True))


if __name__=='__main__': main()
