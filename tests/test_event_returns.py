"""Independent economic examples and prefix invariance, not implementation mirrors."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from event_returns import EventReturns


class EventReturnTest(unittest.TestCase):
    def prices(self, entry=100, exit=110):
        return {('d1','A'):{'open':entry,'close':entry},
                ('d4','A'):{'open':exit,'close':exit}}

    def test_no_event_and_decimal_small_prices(self):
        self.assertEqual(EventReturns(self.prices()).between('A','d1','d4'),.1)
        self.assertEqual(EventReturns(self.prices(.03,.06)).between('A','d1','d4'),1)

    def test_cash_and_split_crossed_inside_window(self):
        # Raw price halves in a 2-for-1 split; no economic loss.
        events=[('A','d2','split',100,50)]
        self.assertEqual(EventReturns(self.prices(100,50),events).between('A','d1','d4'),0)
        # Ex-dividend 100 -> reference 98, exit 107.8: adjusted growth 10%.
        events=[('A','d4','dividend',100,98)]
        self.assertEqual(EventReturns(self.prices(100,107.8),events).between('A','d1','d4'),.1)
        # Both kinds compound, without an intermediate rounded endpoint.
        events=[('A','d2','split',100,50),('A','d3','dividend',50,49)]
        self.assertEqual(EventReturns(self.prices(100,53.9),events).between('A','d1','d4'),.1)

    def test_event_on_entry_excluded_event_on_exit_included(self):
        events=[('A','d1','dividend',100,98),('A','d4','split',100,50)]
        self.assertEqual(EventReturns(self.prices(100,50),events).between('A','d1','d4'),0)

    def test_actual_drift_regression_future_dividend_cannot_change_old_return_or_receipt(self):
        prices=self.prices(134.5,134.0)
        initial=EventReturns(prices)
        updated=EventReturns(prices,[('A','d9','dividend',127,125.4)])
        self.assertEqual(initial.between('A','d1','d4'),updated.between('A','d1','d4'))
        self.assertEqual(initial.receipt(['A'],'d1','d4'),updated.receipt(['A'],'d1','d4'))
        old_ratio=134/134.5-1
        rounded_ratio=round(134*125.4/127,4)/round(134.5*125.4/127,4)-1
        self.assertNotEqual(old_ratio,rounded_ratio)  # Actual failing mechanism.

    def test_true_raw_or_inside_event_revision_remains_detectable(self):
        old=EventReturns(self.prices(),[('A','d2','dividend',100,98)])
        revised=EventReturns(self.prices(exit=109),[('A','d2','dividend',100,98)])
        event_revised=EventReturns(self.prices(),[('A','d2','dividend',100,97)])
        for changed in (revised,event_revised):
            self.assertNotEqual(old.between('A','d1','d4'),changed.between('A','d1','d4'))
            self.assertNotEqual(old.receipt(['A'],'d1','d4'),changed.receipt(['A'],'d1','d4'))

    def test_missing_zero_nonfinite_prices_do_not_become_zero_returns(self):
        for value in (None,0,-1,float('inf'),float('nan')):
            self.assertIsNone(EventReturns(self.prices(exit=value)).between('A','d1','d4'))
        self.assertIsNone(EventReturns({}).between('A','d1','d4'))
        with self.assertRaises(ValueError):
            EventReturns(self.prices()).between('A','d4','d1')

    def test_invalid_duplicate_events_are_rejected(self):
        for events in ([('A','d2','dividend',100,0)], [('A','d2','dividend',100,200)],
                       [('A','d2','split',100,1)], [('A','d2','unknown',100,50)],
                       [('A','d2','dividend',100,98)]*2):
            with self.subTest(events=events), self.assertRaises(ValueError):
                EventReturns(self.prices(),events)


if __name__=='__main__':
    unittest.main()
