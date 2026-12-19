"""Plot the wavelength spectrum of a 5,800 K blackbody."""

import math
from pathlib import Path

import matplotlib.pyplot as plt

from photon_energy import LIGHT_SPEED_M_S, PLANCK_J_S, photon_energy_j

BOLTZMANN_J_K = 1.380649e-23
TEMPERATURE_K = 5800
EXAMPLES_NM = (450, 500, 650)


def radiance_per_nm(wavelength_nm, temperature_k):
    """Return blackbody spectral radiance in W / (m² sr nm)."""
    if not math.isfinite(temperature_k) or temperature_k <= 0:
        raise ValueError("Temperature must be positive and finite.")

    # The exponent in Planck's law uses Day 3's photon energy, hc / wavelength.
    exponent = photon_energy_j(wavelength_nm) / (BOLTZMANN_J_K * temperature_k)
    wavelength_m = wavelength_nm * 1e-9
    numerator = 2 * PLANCK_J_S * LIGHT_SPEED_M_S**2 / wavelength_m**5
    # Write 1 / (exp(x) - 1) as exp(-x) / (1 - exp(-x)) to avoid overflow.
    denominator = -math.expm1(-exponent)  # 1 - exp(-x)
    per_meter = numerator * math.exp(-exponent) / denominator
    return per_meter * 1e-9


def save_spectrum(output):
    """Mark three visible wavelengths on the same spectrum."""
    wavelengths = range(100, 2001, 5)
    values = [radiance_per_nm(w, TEMPERATURE_K) for w in wavelengths]

    fig, ax = plt.subplots(figsize=(8, 4.5), layout="constrained")
    ax.axvspan(400, 700, color="#f5e7bf", alpha=0.6, label="Approx. visible range")
    ax.plot(wavelengths, values, color="#174b71", linewidth=2.5)
    for w, color in zip(EXAMPLES_NM, ("#2854bc", "#008367", "#c23532")):
        value = radiance_per_nm(w, TEMPERATURE_K)
        ax.scatter(w, value, color=color, zorder=3, label=f"{w} nm")

    ax.set_title(f"Blackbody spectrum at {TEMPERATURE_K:,} K")
    ax.set_xlabel("Wavelength (nm)")
    ax.set_ylabel("Spectral radiance (W / m² / sr / nm)")
    ax.set_xlim(100, 2000)
    ax.set_ylim(bottom=0)
    ax.grid(axis="y", alpha=0.2)
    ax.legend()
    fig.savefig(output, dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    for wavelength in EXAMPLES_NM:
        radiance = radiance_per_nm(wavelength, TEMPERATURE_K)
        print(f"{wavelength} nm: {radiance:,.1f} W / (m² sr nm)")

    output = Path("assets/blackbody_spectrum.png")
    output.parent.mkdir(exist_ok=True)
    save_spectrum(output)
    print(f"Saved {output}")
