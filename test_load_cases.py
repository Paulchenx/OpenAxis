# SPDX-License-Identifier: MIT
import csv
from pathlib import Path
import unittest

from load_cases import HEADER, PAYLOADS, rows


class TestScreening(unittest.TestCase):
    def test_reference(self):
        with Path(__file__).with_name("LoadCases.csv").open(newline="") as stream:
            header, *reference = csv.reader(stream)
        self.assertEqual(header, HEADER)
        actual = [row for p in PAYLOADS for row in rows(p)]
        self.assertEqual(len(actual), 36)
        self.assertEqual(len(reference), len(actual))
        for expected, result in zip(reference, actual):
            self.assertEqual(expected[1], result[1])
            for i in [0, *range(2, 9)]:
                self.assertAlmostEqual(float(expected[i]), result[i], places=7)

    def test_shoulder_moment(self):
        for p in [0, .75, 5]:
            self.assertAlmostEqual(list(rows(p))[1][5], 6.65118 + 5.886*p)

    def test_base_reactions(self):
        base = next(rows(.5))
        self.assertAlmostEqual(base[3], 2.55*9.81)
        self.assertEqual(base[4:6], [0, 0])

    def test_invalid_loads(self):
        for p in [-1, float("inf"), float("nan")]:
            with self.assertRaises(ValueError):
                list(rows(p))
