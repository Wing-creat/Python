"""Checks for the wavelength form of Planck's law."""

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "06_Astronomy"))

from blackbody_spectrum import radiance_per_nm, save_spectrum
from compare_blackbody_spectra import sample_spectrum
from stellar_temperature import EXAMPLE_TEMPERATURES_K, peak_wavelength_nm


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


class SpectrumComparisonTests(unittest.TestCase):
    def test_normalized_spectrum_reproduces_day_four_ratios(self):
        peak, values = sample_spectrum(5800, [450, 500, 650])
        self.assertEqual(peak, 500)
        self.assertEqual(values[1], 1.0)
        self.assertAlmostEqual(values[0], 0.973, delta=0.0005)
        self.assertAlmostEqual(values[2], 0.859, delta=0.0005)

    def test_cannot_normalize_when_all_samples_round_to_zero(self):
        with self.assertRaises(ValueError):
            sample_spectrum(5800, [0.5, 1.0])

    def test_sampled_peaks_match_wien_within_half_a_step_for_examples(self):
        for step in (5, 1):
            wavelengths = range(100, 2001, step)
            for temperature in EXAMPLE_TEMPERATURES_K:
                with self.subTest(step=step, temperature=temperature):
                    peak, values = sample_spectrum(temperature, wavelengths)
                    self.assertEqual(peak, wavelengths[values.index(max(values))])
                    predicted = peak_wavelength_nm(temperature)
                    self.assertAlmostEqual(peak, predicted, delta=step / 2)
