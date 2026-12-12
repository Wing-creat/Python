"""Measure square-wave stripe contrast at different spatial frequencies."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from stripe_imaging import image_stripes, line_spread, michelson_contrast


def contrast_sweep(periods, kernel):
    """Measure contrast for even periods with equal bright and dark widths."""
    contrasts = []
    for period in periods:
        # One full cycle repeats exactly because image_stripes wraps the ends.
        target = np.arange(period) < period / 2
        image = image_stripes(target, kernel)
        contrasts.append(michelson_contrast(image))
    return np.array(contrasts)


def main():
    """Compare the same two focus settings as Day 1, from coarse to fine."""
    periods = np.arange(32, 3, -2)
    frequencies = 1 / periods
    focused = contrast_sweep(periods, line_spread(0.0))
    defocused = contrast_sweep(periods, line_spread(0.5))
    loss = focused - defocused
    largest = np.argmax(loss)

    print("Period   Cycles/sample   In focus   Defocused   Loss")
    for i, period in enumerate(periods):
        print(f"{period:6d}   {frequencies[i]:13.4f}   {focused[i]:8.3f}"
              f"   {defocused[i]:9.3f}   {loss[i]:.3f}")

    figure, axis = plt.subplots(figsize=(8, 4.5), layout="constrained")
    axis.plot(frequencies, focused, "o-", label="In focus", color="#1764a5")
    axis.plot(frequencies, defocused, "s-", label="Defocused (0.5 waves)", color="#c45319")

    # Mark the largest measured gap between the two curves.
    x = frequencies[largest]
    midpoint = (focused[largest] + defocused[largest]) / 2
    axis.vlines(x, defocused[largest], focused[largest], color="0.4", linestyles="dashed")
    axis.text(
        x + 0.005, midpoint,
        f"Largest loss: {loss[largest]:.3f}\nPeriod: {periods[largest]} samples",
        va="center",
    )
    axis.set_title("Square-wave stripe contrast vs. spatial frequency")
    axis.set_xlabel("Spatial frequency (cycles per simulation sample)")
    axis.set_ylabel("Michelson contrast")
    axis.set_ylim(0, 1)
    axis.grid(alpha=0.2)
    axis.legend()

    output = Path("assets/stripe_contrast_sweep.png")
    output.parent.mkdir(parents=True, exist_ok=True)
    figure.savefig(output, dpi=150)
    plt.close(figure)
    print(f"Saved {output}")


if __name__ == "__main__":
    main()
