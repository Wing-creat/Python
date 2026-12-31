"""Checks for the point-mass and uniform-sphere rotation curves."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ASTRONOMY = Path(__file__).resolve().parents[1] / "06_Astronomy"
sys.path.insert(0, str(ASTRONOMY))

from galaxy_rotation import circular_speed_km_s, enclosed_mass_solar


class GalaxyRotationTests(unittest.TestCase):
    def check_plot(self, script_name, image_name):
        script = ASTRONOMY / script_name
        with tempfile.TemporaryDirectory() as folder:
            result = subprocess.run([sys.executable, script], cwd=folder, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            image = Path(folder) / "assets" / image_name
            self.assertTrue(image.is_file())
            self.assertTrue(image.read_bytes().startswith(b"\x89PNG\r\n\x1a\n"))

    def test_plot_script_saves_png(self):
        self.check_plot("plot_galaxy_rotation.py", "galaxy_rotation.png")

    def test_comparison_saves_separate_png(self):
        self.check_plot("compare_galaxy_rotation.py", "galaxy_rotation_comparison.png")

    def test_half_radius_encloses_one_eighth_of_the_mass(self):
        self.assertEqual(enclosed_mass_solar(0, 8e10, 10), 0)
        self.assertEqual(enclosed_mass_solar(5, 8e10, 10), 1e10)

    def test_speed_doubles_when_radius_doubles_inside_sphere(self):
        inner = circular_speed_km_s(5, enclosed_mass_solar(5, 1e11, 15))
        outer = circular_speed_km_s(10, enclosed_mass_solar(10, 1e11, 15))
        self.assertAlmostEqual(outer, 2 * inner)

    def test_all_mass_is_enclosed_at_and_beyond_edge(self):
        for radius in (15, 20, 25):
            self.assertEqual(enclosed_mass_solar(radius, 1e11, 15), 1e11)

    def test_invalid_sphere_inputs_are_rejected(self):
        for args in [(-1, 1e11, 15), (5, 0, 15), (5, 1e11, 0),
                     (float("nan"), 1e11, 15), (5, 1e11, float("inf"))]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                enclosed_mass_solar(*args)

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
