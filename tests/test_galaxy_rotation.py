"""Checks for the point-mass rotation curve."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "06_Astronomy"))

from galaxy_rotation import circular_speed_km_s


class GalaxyRotationTests(unittest.TestCase):
    def test_speed_scale_at_ten_kpc(self):
        self.assertAlmostEqual(circular_speed_km_s(10, 1e11), 207.4, delta=0.1)

    def test_four_times_the_radius_halves_the_speed(self):
        inner = circular_speed_km_s(5, 1e11)
        outer = circular_speed_km_s(20, 1e11)
        self.assertAlmostEqual(outer, inner / 2)

    def test_four_times_the_mass_doubles_the_speed(self):
        speed = circular_speed_km_s(10, 1e11)
        self.assertAlmostEqual(circular_speed_km_s(10, 4e11), 2 * speed)

    def test_invalid_radius_or_mass_is_rejected(self):
        for value in (0, -1, float("inf"), float("nan")):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    circular_speed_km_s(value, 1e11)
                with self.assertRaises(ValueError):
                    circular_speed_km_s(10, value)
