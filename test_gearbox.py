# SPDX-License-Identifier: MIT
import math
import unittest

from gearbox import compare


class GearboxTests(unittest.TestCase):
    def test_reference(self):
        result = compare(40)
        self.assertAlmostEqual(result["available_Nm"], 16.8)
        self.assertAlmostEqual(result["output_rad_s"], .5)
        self.assertAlmostEqual(result["required_Nm"], 15.75893, places=5)

    def test_power_balance_without_rotor_or_limit(self):
        for ratio in [1, 40, 150]:
            r = compare(ratio)
            self.assertAlmostEqual(r["available_Nm"] * r["output_rad_s"], .6 * 20 * .7)

    def test_reducer_limit(self):
        self.assertEqual(compare(150, limit=30)["available_Nm"], 30)
        self.assertLess(compare(150, limit=30, payload=5)["margin_Nm"], 0)

    def test_rotor_can_reverse_result(self):
        self.assertGreater(compare(150, payload=5)["margin_Nm"], 0)
        self.assertLess(compare(150, payload=5, rotor=.0001)["margin_Nm"], 0)

    def test_invalid_inputs(self):
        for key, value in [("efficiency", 0), ("efficiency", 1.01), ("payload", -1),
                           ("ratio", .9), ("limit", 0), ("speed", math.inf),
                           ("rotor", -1), ("torque", math.nan)]:
            with self.subTest(key=key), self.assertRaises(ValueError):
                compare(**{"ratio": 90, key: value})
