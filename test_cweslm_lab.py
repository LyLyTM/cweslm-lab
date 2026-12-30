import unittest
from fractions import Fraction as F
from cweslm_lab import *

class TestCweSlm(unittest.TestCase):
    def test_total_correct_unique(self):
        self.assertEqual(total_correct_bounds(ACC_PRE), [54])
        self.assertEqual(total_correct_bounds(ACC_POST), [509])

    def test_positives_unique(self):
        self.assertEqual(positives_from_trivial_f1(), [107])
        self.assertEqual(F(214, 307), F(2*107, 200+107))

    def test_trivial_accuracy(self):
        self.assertEqual(F(107, 200), F(535, 1000))

    def test_parseable_bounds(self):
        b = parseable_bounds()
        self.assertEqual(b["a0_min"], F(482, 1000))
        self.assertLess(b["r0_max"], F(15, 100))  # <15% parse được ban đầu

    def test_cwe_counts_exact(self):
        c = cwe_counts()
        self.assertEqual(c["total"], 206)
        self.assertEqual(c["best"], 80)
        self.assertEqual(c["rest_avg_pct"], 21)
        self.assertEqual(c["gpt"], 17)

    def test_cwe_of_vulnerable(self):
        self.assertAlmostEqual(float(F(80, 107)), 0.7477, places=3)
        self.assertAlmostEqual(float(F(206, 428)), 0.4813, places=3)

    def test_gap_closed(self):
        self.assertAlmostEqual(float(gap_closed(COS_PRE, COS_POST)), 0.5493, places=3)
        self.assertAlmostEqual(float(gap_closed(BERT_PRE, BERT_POST)), 0.6576, places=3)

    def test_gpt_ratios(self):
        self.assertAlmostEqual(float(CWE_BEST/GPT_CWE), 4.7059, places=3)
        self.assertAlmostEqual(float(gap_closed(TRIVIAL_F1, GPT_F1)), 0.0855, places=3)

    def test_se(self):
        self.assertAlmostEqual(se_accuracy()*100, 3.40, places=1)

    def test_accuracy_gain_vs_trivial(self):
        # 63,6 - 53,5 = 10,1 điểm; cắt 21,7% lỗi của mốc tầm thường
        self.assertAlmostEqual(63.6-53.5, 10.1, places=6)
        self.assertAlmostEqual(float((F(465,1000)-F(364,1000))/F(465,1000)), 0.2172, places=3)

if __name__ == "__main__":
    unittest.main()
