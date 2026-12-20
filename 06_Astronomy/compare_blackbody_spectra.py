"""Compare sampled blackbody spectra with Wien's peak wavelengths."""

from pathlib import Path

import matplotlib.pyplot as plt

from blackbody_spectrum import radiance_per_nm
from stellar_temperature import EXAMPLE_TEMPERATURES_K, peak_wavelength_nm


def sample_spectrum(temperature_k, wavelengths_nm):
    """Find the brightest sample before scaling the curve to a peak of one."""
    values = [radiance_per_nm(w, temperature_k) for w in wavelengths_nm]
    maximum = max(values)
    if maximum == 0:
        raise ValueError("All samples are zero. Try a wider wavelength range.")
    peak = wavelengths_nm[values.index(maximum)]
    return peak, [value / maximum for value in values]


if __name__ == "__main__":
    coarse = range(100, 2001, 5)
    fine = range(100, 2001, 1)
    colors = ("#ac382d", "#cf7308", "#00826c", "#2168b3", "#623c99")
    fig, ax = plt.subplots(figsize=(9, 5), layout="constrained")
    ax.axvspan(400, 700, color="#f5e7bf", alpha=0.5, label="Approx. visible range")

    print("Peak wavelengths and absolute errors (nm)")
    print("Temp (K)      Wien   5 nm grid    Error   1 nm grid    Error")
    for temperature, color in zip(EXAMPLE_TEMPERATURES_K, colors):
        coarse_peak, _ = sample_spectrum(temperature, coarse)
        fine_peak, curve = sample_spectrum(temperature, fine)
        predicted = peak_wavelength_nm(temperature)
        coarse_error = abs(coarse_peak - predicted)
        fine_error = abs(fine_peak - predicted)
        print(
            f"{temperature:8d}  {predicted:8.3f}  {coarse_peak:10d}  {coarse_error:7.3f}"
            f"  {fine_peak:10d}  {fine_error:7.3f}"
        )

        ax.plot(fine, curve, color=color, linewidth=2, label=f"{temperature:,} K")
        ax.scatter(fine_peak, 1, color=color, zorder=3)
        ax.annotate(
            str(fine_peak), (fine_peak, 1), xytext=(0, 9),
            textcoords="offset points", ha="center", color=color,
        )

    ax.set_title("Blackbody spectra: peak wavelengths on a 1 nm grid")
    ax.set_xlabel("Wavelength (nm)")
    ax.set_ylabel("Radiance relative to each curve's peak")
    ax.set_xlim(100, 2000)
    ax.set_ylim(0, 1.12)
    ax.grid(axis="y", alpha=0.2)
    ax.legend(loc="upper right")

    output = Path("assets/blackbody_comparison.png")
    output.parent.mkdir(exist_ok=True)
    fig.savefig(output, dpi=150)
    plt.close(fig)
    print(f"Saved {output}")
