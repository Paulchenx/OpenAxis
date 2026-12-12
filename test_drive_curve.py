# SPDX-License-Identifier: MIT
from io import StringIO
import unittest

from drive_curve import read_curve, interpolate, screen


class CurveTests(unittest.TestCase):
    def setUp(self):
        self.data = read_curve(StringIO("speed_rad_s,torque_Nm\n10,0.8\n30,0.4\n"))

    def test_interpolation(self):
        self.assertAlmostEqual(interpolate(self.data, 20), .6)

    def test_endpoints(self):
        for x, y in self.data:
            self.assertEqual(interpolate(self.data, x), y)

    def test_no_extrapolation(self):
        for ratio in [10, 70]:
            result = screen(self.data, ratio, .5)
            self.assertEqual(result[-1], "outside_curve")
            self.assertIsNone(result[-2])

    def test_same_speed_different_torque(self):
        a, b = [screen(self.data, r, .5) for r in [20, 60]]
        self.assertEqual(a[1]/20, b[1]/60)
        self.assertAlmostEqual(a[3], 11.2)
        self.assertAlmostEqual(b[3], 16.8)
        self.assertEqual(a[-1], "shortfall")
        self.assertEqual(b[-1], "nonnegative_margin")

    def test_cap(self):
        self.assertEqual(screen(self.data, 60, .5, limit=9)[3], 9)

    def test_input_rejection(self):
        for bad in ["", "1,2", "1,2\n1,3", "2,1\n1,2", "1,2\n3,nan", "1,-1\n2,1"]:
            with self.assertRaises(ValueError):
                read_curve(StringIO("speed_rad_s,torque_Nm\n"+bad))
        with self.assertRaises(ValueError):
            read_curve(StringIO("rpm,Nm\n10,2\n20,1"))

    def test_invalid_operation(self):
        for speed in [0, -1, float("inf")]:
            with self.assertRaises(ValueError):
                screen(self.data, 20, speed)
        with self.assertRaises(ValueError):
            screen(self.data, 900, .5, efficiency=2)
