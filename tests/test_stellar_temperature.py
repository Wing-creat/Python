"""Checks for Wien's displacement law."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "06_Astronomy"))

from stellar_temperature import peak_wavelength_nm


class StellarTemperatureTests(unittest.TestCase):
    def test_5800_kelvin_peaks_near_500_nm(self):
        self.assertAlmostEqual(peak_wavelength_nm(5800), 500, delta=1)

    def test_doubling_temperature_halves_peak_wavelength(self):
        self.assertAlmostEqual(peak_wavelength_nm(6000), peak_wavelength_nm(3000) / 2)

    def test_invalid_temperatures_are_rejected(self):
        for temperature in (0, -10, float("nan"), float("inf")):
            with self.subTest(temperature=temperature):
                with self.assertRaises(ValueError):
                    peak_wavelength_nm(temperature)
