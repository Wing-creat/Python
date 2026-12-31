"""Spread the Day 1 point mass over a uniform sphere and compare orbits."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from galaxy_rotation import (
    CENTRAL_MASS_SOLAR, EXAMPLE_RADII_KPC, circular_speed_km_s, enclosed_mass_solar,
)

SPHERE_RADIUS_KPC = 15  # Illustrative edge, not an observed galaxy size


if __name__ == "__main__":
    radii = np.linspace(EXAMPLE_RADII_KPC[0], EXAMPLE_RADII_KPC[-1], 201)
    masses = [enclosed_mass_solar(r, CENTRAL_MASS_SOLAR, SPHERE_RADIUS_KPC) for r in radii]
    sphere_speeds = [circular_speed_km_s(r, m) for r, m in zip(radii, masses)]
    point_speeds = [circular_speed_km_s(r, CENTRAL_MASS_SOLAR) for r in radii]

    fig, (mass_ax, speed_ax) = plt.subplots(1, 2, figsize=(11, 5.3))
    fig.subplots_adjust(left=0.075, right=0.98, bottom=0.14, top=0.74, wspace=0.22)
    fig.suptitle("Galaxy rotation curves", x=0.075, y=0.96, ha="left", weight="bold", fontsize=18)
    fig.text(0.075, 0.855, rf"Total mass: ${CENTRAL_MASS_SOLAR / 1e11:g}\times 10^{{11}}\,M_\odot$"
                           rf"     Sphere radius: $R = {SPHERE_RADIUS_KPC}$ kpc")

    orange, blue, teal = "#b64713", "#21568b", "#006c64"
    inside = radii <= SPHERE_RADIUS_KPC
    outside = radii >= SPHERE_RADIUS_KPC
    mass_ax.set_title("(a)  Enclosed mass", loc="left", weight="bold", pad=10)
    mass_ax.set_ylabel(r"Mass within $r$  ($10^9\,M_\odot$)")
    mass_ax.set_ylim(0, 120)
    speed_ax.set_title("(b)  Circular speed", loc="left", weight="bold", pad=10)
    speed_ax.set_ylabel("Circular speed (km/s)")
    speed_ax.set_ylim(0, 350)

    # The models coincide outside the sphere. Draw that part only once.
    for ax, sphere, point in [
        (mass_ax, np.array(masses) / 1e9, np.full_like(radii, CENTRAL_MASS_SOLAR / 1e9)),
        (speed_ax, np.array(sphere_speeds), np.array(point_speeds)),
    ]:
        ax.axvspan(radii[0], SPHERE_RADIUS_KPC, color="#fcf5ed", zorder=0)
        ax.axvline(SPHERE_RADIUS_KPC, color="#77818c", linestyle=":", linewidth=1.4)
        ax.plot(radii[inside], point[inside], "--", color=blue, lw=2.4, label="Point mass")
        ax.plot(radii[inside], sphere[inside], color=orange, lw=2.6, label="Uniform sphere")
        ax.plot(radii[outside], point[outside], color=teal, lw=2.6, label="Both models")
        ax.set_xlabel(r"Orbital radius $r$ (kpc)")
        ax.set_xlim(radii[0], radii[-1])
        ax.set_xticks(EXAMPLE_RADII_KPC)
        ax.grid(axis="y", color="#77818c", alpha=0.16)
        ax.spines[["top", "right"]].set_visible(False)
    fig.legend(*mass_ax.get_legend_handles_labels(), ncol=3, frameon=False,
               loc="upper right", bbox_to_anchor=(0.99, 0.96))

    mass_ax.text(SPHERE_RADIUS_KPC, 110, "Sphere edge", ha="center", va="center",
                 color="#465464", bbox={"facecolor": "white", "edgecolor": "none", "pad": 2})
    mass_ax.text(9, 50, r"$M(<r)\propto r^3$", ha="center", color=orange, fontsize=13)
    mass_ax.text(20, 87, r"$M(<r)=M_{\rm total}$", ha="center", color=teal, fontsize=12)
    speed_ax.text(9, 66, r"$v\propto r$", color=orange, fontsize=13)
    speed_ax.text(20, 113, r"$v\propto r^{-1/2}$", ha="center", color=teal, fontsize=13)
    edge_speed = circular_speed_km_s(SPHERE_RADIUS_KPC, CENTRAL_MASS_SOLAR)
    speed_ax.scatter(SPHERE_RADIUS_KPC, edge_speed, color=orange, edgecolor="white", s=65, zorder=3)
    speed_ax.annotate(
        f"Uniform sphere peak\n{edge_speed:.1f} km/s at {SPHERE_RADIUS_KPC} kpc",
        xy=(SPHERE_RADIUS_KPC, edge_speed), xytext=(17, 260),
        arrowprops={"arrowstyle": "->", "color": "#465464", "shrinkB": 6},
    )

    output = Path("assets/galaxy_rotation_comparison.png")
    output.parent.mkdir(exist_ok=True)
    fig.savefig(output, dpi=180)
    plt.close(fig)
    print(f"Saved {output}")
