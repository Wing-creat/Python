"""Checks for the point-mass rotation curve."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ASTRONOMY = Path(__file__).resolve().parents[1] / "06_Astronomy"
sys.path.insert(0, str(ASTRONOMY))

from galaxy_rotation import circular_speed_km_s


class GalaxyRotationTests(unittest.TestCase):
    def test_plot_script_saves_png(self):
        script = ASTRONOMY / "plot_galaxy_rotation.py"
        with tempfile.TemporaryDirectory() as folder:
            result = subprocess.run([sys.executable, script], cwd=folder, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            image = Path(folder) / "assets" / "galaxy_rotation.png"
            self.assertTrue(image.is_file())
            self.assertTrue(image.read_bytes().startswith(b"\x89PNG\r\n\x1a\n"))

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
