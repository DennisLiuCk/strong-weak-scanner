"""Actual close/open/overnight and hypothesis contracts use one event method."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import hypotheses as hyp
import validation_metrics as vm
import validation_progress as vp
from event_returns import EventReturns


class FormalOutcomeTest(unittest.TestCase):
    def test_formal_archive_and_hypothesis_source_payloads_match_their_receipts(self):
        import hashlib,json
        root=Path(__file__).resolve().parents[1]
        folder=root/'reports/formal_rounds/validation-v2-20261009'
        manifest=json.loads((folder/'manifest.json').read_text(encoding='utf-8'))
        for name,receipt in manifest['files'].items():
            self.assertEqual(hashlib.sha256((folder/name).read_bytes()).hexdigest(),receipt['sha256'],name)
        path=Path(hyp.LEGACY_ARCHIVES['H1v2']['path'])
        archive=json.loads(path.read_text(encoding='utf-8'))
        for name,receipt in archive['source_files'].items():
            self.assertEqual(hashlib.sha256(receipt['source'].encode('utf-8')).hexdigest(),receipt['sha256_lf'],name)

    def test_close_open_and_overnight_ex_dividend_are_aligned(self):
        prices={(0,'A'):{'open':100,'close':100},(1,'A'):{'open':98,'close':107.8},
                (2,'A'):{'open':107.8,'close':107.8}}
        old=EventReturns(prices,[('A',1,'dividend',100,98)])
        newer=EventReturns(prices,[('A',1,'dividend',100,98),('A',9,'split',100,50)])
        for provider in (old,newer):
            self.assertEqual(provider.between('A',0,1,entry_field='close',exit_field='open'),0)
            self.assertEqual(provider.between('A',0,1,entry_field='close',exit_field='close'),.1)
            self.assertEqual(provider.between('A',1,2),.1)

    def test_cohort_uses_raw_event_return_same_peers_and_cost(self):
        days=list(range(6))
        rows={str(i):{'tier':'s' if i==0 else 'other'} for i in range(6)}
        prices={(d,s):{'open':100,'close':100} for d in days for s in rows}
        for s in rows: prices[4,s]['open']=55 if s=='0' else 102
        provider=EventReturns(prices,[('0',3,'split',100,50)])
        result,cover=vm.fixed_hold_net_series({0:rows},days,provider,lambda *args:'G','s',3,.585)
        self.assertAlmostEqual(result[0],10-2-.585)
        self.assertEqual(cover[0],{'selected':1,'evaluated':1,'excluded':0})

    def test_hypothesis_difference_recomputed_from_raw_dividend_example(self):
        # Eight momentum leaders, chip-supported half grows 7.8%, other half 2%.
        ids=[str(i) for i in range(8)]
        prices={(d,s):{'open':100,'close':100} for d in range(6) for s in ids}
        for s in ids: prices[4,s]['open']=53.9 if int(s)>=4 else 102
        events=[(s,3,'split',100,50) for s in ids if int(s)>=4]
        rows={s:{'s_price':1,'s_foreign':int(s)} for s in ids}
        ctx={'dates':list(range(6)),'scores':{0:rows},'groups':['G'],
             'grp_of':lambda *args:'G','shift':lambda d,n:d+n if d+n<6 else None,
             'outcomes':EventReturns(prices,events)}
        # 53.9 / 100 / .5 = 1.078, so 7.8% minus 2% = 5.8pp.
        self.assertAlmostEqual(hyp.eval_momentum_chip_agreement(ctx,3)[0],5.8)


if __name__=='__main__': unittest.main()
