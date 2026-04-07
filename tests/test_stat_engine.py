# test_stat_engine.py
"""
Unit Testing for Statistical Engine
-----------------------------------
This test suite validates the core statistical functions:
- mean
- median
- standard deviation / variance

Uses Python's built-in unittest framework.

Tests included:
1. Correct mean and median calculations for odd and even lists.
2. Graceful error handling for empty lists.
3. Correct standard deviation output matching known outcomes.
"""

import os
import sys
import unittest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.stat_engine import StatEngine


def mean(data):
    return StatEngine(data).get_mean()


def median(data):
    return StatEngine(data).get_median()


def std_dev(data):
    # The expected value in this test uses population standard deviation.
    return StatEngine(data).get_standard_deviation(is_sample=False)

class TestStatEngine(unittest.TestCase):

    # ---------------------------
    # Test mean calculation
    # ---------------------------
    def test_mean_odd_list(self):
        data = [1, 3, 5]
        self.assertEqual(mean(data), 3, "Mean of odd list incorrect")

    def test_mean_even_list(self):
        data = [2, 4, 6, 8]
        self.assertEqual(mean(data), 5, "Mean of even list incorrect")

    # ---------------------------
    # Test median calculation
    # ---------------------------
    def test_median_odd_list(self):
        data = [7, 1, 3]
        self.assertEqual(median(data), 3, "Median of odd list incorrect")

    def test_median_even_list(self):
        data = [2, 4, 6, 8]
        self.assertEqual(median(data), 5, "Median of even list incorrect")

    # ---------------------------
    # Test empty list handling
    # ---------------------------
    def test_mean_empty_list(self):
        data = []
        with self.assertRaises(ValueError):
            mean(data)

    def test_median_empty_list(self):
        data = []
        with self.assertRaises(ValueError):
            median(data)

    # ---------------------------
    # Test standard deviation
    # ---------------------------
    def test_std_dev_known_value(self):
        data = [2, 4, 4, 4, 5, 5, 7, 9]  # Known population std_dev = 2
        self.assertAlmostEqual(std_dev(data), 2, places=5,
                               msg="Standard deviation does not match expected value")

# ---------------------------
# Run the tests
# ---------------------------
if __name__ == "__main__":
    unittest.main()