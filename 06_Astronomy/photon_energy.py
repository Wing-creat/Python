"""Calculate the energy of one photon at each blackbody peak wavelength."""

import math

from stellar_temperature import EXAMPLE_TEMPERATURES_K, peak_wavelength_nm

PLANCK_J_S = 6.62607015e-34
LIGHT_SPEED_M_S = 299_792_458
JOULES_PER_EV = 1.602176634e-19


def photon_energy_j(wavelength_nm):
    """Return the energy in joules of a photon with this vacuum wavelength."""
    if not math.isfinite(wavelength_nm) or wavelength_nm <= 0:
        raise ValueError("Wavelength must be positive and finite.")

    wavelength_m = wavelength_nm * 1e-9
    frequency_hz = LIGHT_SPEED_M_S / wavelength_m
    return PLANCK_J_S * frequency_hz


if __name__ == "__main__":
    print("Temperature (K)   Peak (nm)   Energy (J)   Energy (eV)")
    for temperature in EXAMPLE_TEMPERATURES_K:
        peak = peak_wavelength_nm(temperature)
        energy_j = photon_energy_j(peak)
        energy_ev = energy_j / JOULES_PER_EV
        print(f"{temperature:15d}   {peak:9.1f}   {energy_j:10.3e}   {energy_ev:11.3f}")
