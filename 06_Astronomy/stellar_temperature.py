"""Estimate the peak wavelength of a star modeled as a blackbody."""


import math

WIEN_CONSTANT_NM_K = 2_897_772  # Wien's wavelength constant in nm K
EXAMPLE_TEMPERATURES_K = (3000, 4500, 5800, 8000, 12000)


def peak_wavelength_nm(temperature_k):
    """Return the peak of the spectrum per unit wavelength, in nanometers."""
    if not math.isfinite(temperature_k) or temperature_k <= 0:
        raise ValueError("Temperature must be positive and finite in kelvin.")
    return WIEN_CONSTANT_NM_K / temperature_k


if __name__ == "__main__":
    print("Temperature (K)   Peak wavelength (nm)")
    for temperature in EXAMPLE_TEMPERATURES_K:
        peak = peak_wavelength_nm(temperature)
        print(f"{temperature:15d}   {peak:20.1f}")
