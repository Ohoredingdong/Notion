import unittest
from research_daily_price_precision import classify_interval as classify


class Controls(unittest.TestCase):
    def test_observed_display_conditional_rounding(self):
        b = '0.6378145992300148'
        self.assertEqual(classify('44.48', '44.20', '0', '0', b), 'flat')
        self.assertEqual(classify('44.48', '44.20', '.005', '.005', b), 'ambiguous')
        self.assertEqual(classify('44.48', '44.20', None, None, b), 'unverified')

    def test_exact_and_robust(self):
        for c, expected in [('102', 'up'), ('98', 'down'), ('100', 'flat')]:
            self.assertEqual(classify('100', c, '.01', '.01', '1'), expected)

    def test_crossing(self):
        for c in ('101', '99'):
            self.assertEqual(classify('100', c, '.01', '.01', '1'), 'ambiguous')

    def test_strict_boundary(self):
        for c in ('101', '99'):
            self.assertEqual(classify('100', c, '0', '0', '1'), 'flat')

    def test_invalid(self):
        for args in [('0','1','0','0','1'), ('1','1','1','0','1'), ('1','1','0','1','1'), ('1','1','-.01','0','1'), ('1','1','0','0','-1'), ('nan','1','0','0','1'), ('1','1',0,'0','1')]:
            self.assertEqual(classify(*args), 'unverified')


if __name__ == '__main__':
    unittest.main(verbosity=2)
