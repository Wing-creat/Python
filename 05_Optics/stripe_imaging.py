"""Compare coarse and fine periodic stripes under optical defocus."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from scipy.ndimage import convolve1d

from fourier_optics import (
    calculate_far_field_intensity,
    create_circular_aperture,
    create_coordinate_grid,
    create_defocused_field,
)


def line_spread(defocus_waves):
    """Sum the 2D intensity PSF along the direction parallel to the stripes."""
    x, y = create_coordinate_grid(129, 2.0)
    radius = 0.35
    aperture = create_circular_aperture(x, y, radius)
    field = create_defocused_field(aperture, x, y, radius, defocus_waves)
    intensity = calculate_far_field_intensity(field, normalize=False)
    kernel = intensity.sum(axis=0)
    return kernel / kernel.sum()


def image_stripes(profile, kernel):
    """Blur a repeating intensity profile with a centered line-spread kernel."""
    return convolve1d(np.asarray(profile, dtype=float), kernel, mode="wrap")


def michelson_contrast(profile):
    """Return peak-to-trough contrast, or zero for an all-dark profile."""
    brightest, darkest = np.max(profile), np.min(profile)
    total = brightest + darkest
    return float((brightest - darkest) / total) if total > 0 else 0.0


def main():
    """Save a same-scale image comparison and print the measured contrasts."""
    samples = np.arange(256)
    ideal_kernel = line_spread(0.0)
    defocused_kernel = line_spread(0.5)
    figure, axes = plt.subplots(2, 3, figsize=(10, 4), layout="constrained")
    columns = ("Input", "In focus", "Defocused (0.5 waves)")
    for row, period in enumerate((32, 8)):
        target = (samples % period < period / 2).astype(float)
        profiles = (
            target,
            image_stripes(target, ideal_kernel),
            image_stripes(target, defocused_kernel),
        )
        print(f"Period {period:2d} samples:")
        for column, (label, profile) in enumerate(zip(columns, profiles)):
            contrast = michelson_contrast(profile)
            print(f"  {label}: {contrast:.3f}")
            axis = axes[row, column]
            axis.imshow(
                np.tile(profile[:128], (28, 1)), cmap="gray", vmin=0, vmax=1,
                aspect="auto", interpolation="nearest",
            )
            axis.set_title(f"{label}\n{period} samples/cycle · Contrast {contrast:.3f}")
            axis.set_axis_off()

    output = Path("assets/stripe_imaging.png")
    output.parent.mkdir(parents=True, exist_ok=True)
    figure.savefig(output, dpi=150)
    plt.close(figure)
    print(f"Saved {output}")


if __name__ == "__main__":
    main()
