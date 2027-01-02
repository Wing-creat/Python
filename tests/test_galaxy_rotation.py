"""Checks for the rotation models and the observed NGC 3198 curve."""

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

    def test_observations_plot_runs_outside_repo(self):
        self.check_plot("ngc3198_rotation.py", "ngc3198_rotation.png")

    def test_outer_comparison_saves_separate_png(self):
        self.check_plot("compare_ngc3198.py", "ngc3198_comparison.png")

    def test_fixed_mass_curve_matches_first_outer_point_then_falls(self):
        from compare_ngc3198 import outer_rotation_curve

        radii, observed, errors, model = outer_rotation_curve()
        self.assertEqual(len(radii), 15)
        self.assertEqual((radii[0], observed[0], model[0]), (16.07, 153, 153))
        i = list(radii).index(32.14)
        self.assertEqual((observed[i], errors[i]), (147, 2))
        self.assertAlmostEqual(model[i], 108.19, delta=0.01)
        self.assertAlmostEqual(observed[-1] - model[-1], 56.62, delta=0.01)

    def test_sparc_radii_speeds_and_errors(self):
        from ngc3198_rotation import load_observations

        radii, speeds, errors = load_observations()
        self.assertEqual(len(radii), 43)
        self.assertTrue(all(b > a for a, b in zip(radii, radii[1:])))
        self.assertTrue(all(error > 0 for error in errors))
        self.assertEqual((radii[0], speeds[0], errors[0]), (0.32, 24.4, 35.9))
        self.assertEqual((radii[-1], speeds[-1], errors[-1]), (44.08, 149, 3))
        outer = speeds[radii >= 15]
        self.assertEqual((len(outer), min(outer), max(outer)), (15, 146, 154))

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
