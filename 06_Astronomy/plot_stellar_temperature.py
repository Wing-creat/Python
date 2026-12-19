"""Plot the blackbody peak wavelength as a function of temperature."""

from pathlib import Path

import matplotlib.pyplot as plt

from stellar_temperature import EXAMPLE_TEMPERATURES_K, peak_wavelength_nm


if __name__ == "__main__":
    temperatures = range(3000, 12001, 50)
    wavelengths = [peak_wavelength_nm(t) for t in temperatures]

    fig, ax = plt.subplots(figsize=(8, 4.5), layout="constrained")
    ax.plot(temperatures, wavelengths, color="#176498", linewidth=2.5)
    for temperature in EXAMPLE_TEMPERATURES_K:
        peak = peak_wavelength_nm(temperature)
        ax.scatter(temperature, peak, color="#c24b16", zorder=3)
        ax.annotate(
            f"{peak:.1f} nm", (temperature, peak),
            xytext=(20, 12), textcoords="offset points", ha="center",
        )

    ax.set_title("Wien's law: hotter blackbodies peak at shorter wavelengths")
    ax.set_xlabel("Temperature (K)")
    ax.set_ylabel("Peak wavelength (nm)")
    ax.set_xticks(EXAMPLE_TEMPERATURES_K)
    ax.set_ylim(150, 1100)
    ax.margins(x=0.11)
    ax.grid(alpha=0.2)

    output = Path("assets/stellar_temperature.png")
    output.parent.mkdir(exist_ok=True)
    fig.savefig(output, dpi=150)
    plt.close(fig)
    print(f"Saved {output}")
