"""Plot the observed rotation curve of NGC 3198 from SPARC Table 2."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


def load_observations():
    """Return radius (kpc), observed speed and its random error (both km/s)."""
    path = Path(__file__).parent / "data" / "ngc3198.csv"
    return np.loadtxt(path, delimiter=",", skiprows=1, unpack=True)


if __name__ == "__main__":
    radii, speeds, errors = load_observations()
    # Use Day 3's radius as a reference, not a measured edge of NGC 3198.
    outer = radii >= 15
    print(f"NGC 3198: {len(radii)} measurements, {radii[0]:.2f} to {radii[-1]:.2f} kpc")
    print(f"At r >= 15 kpc: {outer.sum()} speeds, {speeds[outer].min():g} to "
          f"{speeds[outer].max():g} km/s")

    fig, (full, zoom) = plt.subplots(1, 2, figsize=(11, 5), width_ratios=[1.45, 1])
    fig.subplots_adjust(left=0.075, right=0.98, bottom=0.15, top=0.74, wspace=0.24)
    fig.suptitle("NGC 3198: observed rotation curve", x=0.075, y=0.96,
                 ha="left", weight="bold", fontsize=18)
    fig.text(0.075, 0.855, "SPARC  /  Lelli, McGaugh & Schombert (2016)     "
                           "Vertical bars show reported random errors")

    full.set_title("(a)  All measurements", loc="left", weight="bold", pad=10)
    full.axvspan(15, 45, color="#e8f5f2")
    full.errorbar(radii, speeds, yerr=errors, fmt="o", color="#21568b", ms=4, capsize=2)
    full.set_xlim(-0.5, 45)
    full.set_ylim(-20, 180)
    full.set_ylabel("Observed speed (km/s)")

    zoom.set_title("(b)  Outer region: r ≥ 15 kpc", loc="left", weight="bold", pad=10)
    zoom.set_facecolor("#e8f5f2")
    zoom.errorbar(radii[outer], speeds[outer], yerr=errors[outer],
                  fmt="o", color="#006c64", ms=5, capsize=3)
    zoom.set_xlim(15, 45)
    zoom.set_ylim(140, 160)
    zoom.set_yticks([140, 145, 150, 155, 160])
    zoom.set_ylabel("Observed speed (km/s)")

    for ax in (full, zoom):
        ax.set_xlabel("Galactocentric radius (kpc)")
        ax.grid(axis="y", color="#77818c", alpha=0.25)
        ax.spines[["top", "right"]].set_visible(False)

    output = Path("assets/ngc3198_rotation.png")
    output.parent.mkdir(exist_ok=True)
    fig.savefig(output, dpi=180)
    plt.close(fig)
    print(f"Saved {output}")
