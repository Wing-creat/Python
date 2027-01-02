"""Compare the outer rotation curve of NGC 3198 with a fixed enclosed mass."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from ngc3198_rotation import load_observations


def outer_rotation_curve():
    """Match the first outer speed, then predict the rest with v proportional to 1/sqrt(r)."""
    radii, observed, errors = load_observations()
    outer = radii >= 15  # Same selection as Day 4, not a measured galaxy edge.
    radii = radii[outer]
    observed = observed[outer]

    # Dividing v(r) by v(r0) cancels G and the constant enclosed mass.
    model = observed[0] * np.sqrt(radii[0] / radii)
    return radii, observed, errors[outer], model


if __name__ == "__main__":
    radii, observed, errors, model = outer_rotation_curve()
    gap = observed - model
    # The table contains a measurement at exactly twice the starting radius.
    i = list(radii).index(2 * radii[0])
    print("Radius (kpc)   Observed   Model   Observed - model (km/s)")
    for j in (0, i, len(radii) - 1):
        print(f"{radii[j]:12.2f}   {observed[j]:8.1f}   {model[j]:5.1f}   {gap[j]:6.1f}")
    print(f"Speed drop when radius doubles: {100 * (1 - observed[i] / observed[0]):.1f}% "
          f"observed, {100 * (1 - model[i] / model[0]):.1f}% predicted")

    fig, ax = plt.subplots(figsize=(9, 5))
    fig.subplots_adjust(left=0.10, right=0.97, bottom=0.15, top=0.77)
    fig.suptitle("NGC 3198: what happens when the radius doubles?",
                 x=0.10, y=0.96, ha="left", weight="bold", fontsize=16)
    fig.text(0.10, 0.855, f"Both start at {observed[0]:g} km/s at {radii[0]:.2f} kpc."
             "   Bars show the reported random errors.")

    ax.errorbar(radii, observed, yerr=errors, fmt="o", color="#006c64", capsize=3,
                label="NGC 3198 (SPARC)")
    ax.plot(radii, model, color="#bd541c", lw=2.3, label="Fixed enclosed mass")
    ax.annotate("", xy=(radii[i], model[i]), xytext=(radii[i], observed[i]),
                arrowprops=dict(arrowstyle="<->", shrinkA=9, color="#35465a", lw=1.5))
    ax.text(radii[i] + 0.6, (observed[i] + model[i]) / 2,
            f"{gap[i]:.1f} km/s gap\nat {radii[i]:.2f} kpc", va="center", color="#35465a")

    ax.set(xlim=(15, 45), ylim=(85, 165), xlabel="Galactocentric radius (kpc)",
           ylabel="Circular speed (km/s)")
    ax.grid(axis="y", alpha=0.3)
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(loc="lower left", frameon=False)

    output = Path("assets/ngc3198_comparison.png")
    output.parent.mkdir(exist_ok=True)
    fig.savefig(output, dpi=180)
    plt.close(fig)
    print(f"Saved {output}")
