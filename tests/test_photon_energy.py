"""Checks for photon energy at a given vacuum wavelength."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "06_Astronomy"))

from photon_energy import photon_energy_j
from stellar_temperature import peak_wavelength_nm


class PhotonEnergyTests(unittest.TestCase):
    def test_500_nm_photon_energy_in_joules(self):
        self.assertAlmostEqual(photon_energy_j(500), 3.973e-19, delta=1e-22)

    def test_doubling_temperature_doubles_energy_at_the_peak(self):
        cool = photon_energy_j(peak_wavelength_nm(3000))
        hot = photon_energy_j(peak_wavelength_nm(6000))
        self.assertAlmostEqual(hot / cool, 2.0)

    def test_invalid_wavelengths_are_rejected(self):
        for wavelength in (0, -500, float("nan"), float("inf")):
            with self.subTest(wavelength=wavelength):
                with self.assertRaises(ValueError):
                    photon_energy_j(wavelength)
