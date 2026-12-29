"""Plot circular speed against orbital radius for the Day 1 point mass."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from galaxy_rotation import CENTRAL_MASS_SOLAR, EXAMPLE_RADII_KPC, circular_speed_km_s


if __name__ == "__main__":
    radii = np.linspace(EXAMPLE_RADII_KPC[0], EXAMPLE_RADII_KPC[-1], 201)
    speeds = [circular_speed_km_s(r, CENTRAL_MASS_SOLAR) for r in radii]

    fig, ax = plt.subplots(figsize=(8, 4.5), layout="constrained")
    ax.plot(radii, speeds, color="#176498", linewidth=2.5,
            label=f"Point mass: {CENTRAL_MASS_SOLAR / 1e9:g} billion solar masses")
    for radius in EXAMPLE_RADII_KPC:
        speed = circular_speed_km_s(radius, CENTRAL_MASS_SOLAR)
        ax.scatter(radius, speed, color="#c24b16", edgecolor="white", s=65, zorder=3)
        ax.annotate(f"{speed:.1f}", (radius, speed), xytext=(0, 10),
                    textcoords="offset points", ha="center")

    ax.set_title("Galaxy rotation curve: point-mass model", pad=12)
    ax.set_xlabel("Orbital radius (kpc)")
    ax.set_ylabel("Circular speed (km/s)")
    ax.set_xticks(EXAMPLE_RADII_KPC)
    ax.set_ylim(100, 325)
    ax.grid(axis="y", alpha=0.2)
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(frameon=False)

    output = Path("assets/galaxy_rotation.png")
    output.parent.mkdir(exist_ok=True)
    fig.savefig(output, dpi=150)
    plt.close(fig)
    print(f"Saved {output}")
