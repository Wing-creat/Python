"""Checks for the wavelength form of Planck's law."""

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "06_Astronomy"))

from blackbody_spectrum import radiance_per_nm, save_spectrum


class BlackbodySpectrumTests(unittest.TestCase):
    def test_radiance_scale_at_500_nm(self):
        # W per square meter, steradian, and nanometer (not per meter).
        self.assertAlmostEqual(radiance_per_nm(500, 5800), 26882, delta=1)

    def test_visible_wavelengths_on_both_sides_of_the_peak(self):
        center = radiance_per_nm(500, 5800)
        for wavelength in (450, 650):
            value = radiance_per_nm(wavelength, 5800)
            self.assertGreater(value, 0.8 * center)
            self.assertLess(value, center)

    def test_short_wavelength_tail_is_negligible(self):
        value = radiance_per_nm(1, 5800)
        self.assertGreaterEqual(value, 0)
        self.assertLess(value, 1e-100)

    def test_invalid_inputs_are_rejected(self):
        for invalid in (0, -1, float("nan"), float("inf")):
            with self.assertRaises(ValueError):
                radiance_per_nm(invalid, 5800)
            with self.assertRaises(ValueError):
                radiance_per_nm(500, invalid)

    def test_plot_saves_a_png(self):
        with tempfile.TemporaryDirectory() as folder:
            output = Path(folder) / "spectrum.png"
            save_spectrum(output)
            self.assertTrue(output.is_file())
            self.assertTrue(output.read_bytes().startswith(b"\x89PNG\r\n\x1a\n"))
