"""A suspension exemption must follow the frozen contract, not missing rows."""
import copy
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import validate


class SnapshotCoverageTest(unittest.TestCase):
    def setUp(self):
        self.day = '2026-10-12'
        self.quality = dict(universe=121, eligible=120, price=120, inst=120,
                            margin=121, holding=121, sbl=121, daily_metrics=120,
                            daily_scores=120, market_date=self.day,
                            raw_expected=dict(price=120, inst=120, margin=121,
                                              holding=121, sbl=121))

    def test_frozen_capital_reduction_contract_accepts_absent_price(self):
        self.assertEqual(validate.snapshot_coverage_issues(self.day, self.quality), [])

    def test_zero_trade_row_is_still_required_when_captured_expected_says_so(self):
        self.quality['raw_expected']['price'] = 121
        self.assertEqual(validate.snapshot_coverage_issues(self.day, self.quality),
                         [f'{self.day} price=120/121'])

    def test_missing_price_never_invents_its_own_exemption(self):
        del self.quality['raw_expected']
        self.assertEqual(validate.snapshot_coverage_issues(self.day, self.quality),
                         [f'{self.day} price=120/121'])

    def test_balance_tables_and_actual_signal_holes_remain_visible(self):
        self.quality.update(margin=120, daily_scores=119, market_date='2026-10-08')
        self.quality['raw_expected']['holding'] = 120
        self.assertEqual(validate.snapshot_coverage_issues(self.day, self.quality),
                         [f'{self.day} margin=120/121', f'{self.day} raw_expected.holding 無效',
                          f'{self.day} daily_scores=119/120', f'{self.day} market 僅至 2026-10-08'])

    def test_invalid_expected_counts_cannot_hide_a_hole(self):
        for count in (0, 119, 122, True, None, '120'):
            with self.subTest(count=count):
                q = copy.deepcopy(self.quality)
                q['raw_expected']['price'] = count
                self.assertEqual(validate.snapshot_coverage_issues(self.day, q),
                                 [f'{self.day} raw_expected.price 無效',f'{self.day} price=120/121'])


if __name__ == '__main__':
    unittest.main()
