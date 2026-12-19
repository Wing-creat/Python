"""Checks for Wien's displacement law."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ASTRONOMY = Path(__file__).resolve().parents[1] / "06_Astronomy"
sys.path.insert(0, str(ASTRONOMY))

from stellar_temperature import peak_wavelength_nm


class StellarTemperatureTests(unittest.TestCase):
    def test_plot_script_saves_png(self):
        script = ASTRONOMY / "plot_stellar_temperature.py"
        with tempfile.TemporaryDirectory() as folder:
            subprocess.run([sys.executable, script], cwd=folder, check=True, capture_output=True)
            image = Path(folder) / "assets" / "stellar_temperature.png"
            self.assertTrue(image.is_file())
            self.assertTrue(image.read_bytes().startswith(b"\x89PNG\r\n\x1a\n"))

    def test_5800_kelvin_peaks_near_500_nm(self):
        self.assertAlmostEqual(peak_wavelength_nm(5800), 500, delta=1)

    def test_doubling_temperature_halves_peak_wavelength(self):
        self.assertAlmostEqual(peak_wavelength_nm(6000), peak_wavelength_nm(3000) / 2)

    def test_invalid_temperatures_are_rejected(self):
        for temperature in (0, -10, float("nan"), float("inf")):
            with self.subTest(temperature=temperature):
                with self.assertRaises(ValueError):
                    peak_wavelength_nm(temperature)
