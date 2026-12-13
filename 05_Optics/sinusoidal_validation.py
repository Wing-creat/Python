"""Check sinusoidal stripe contrast against the kernel response."""


import numpy as np

from stripe_imaging import image_stripes, line_spread, michelson_contrast


def compare_contrast(period, kernel):
    """Use an even period and a centered, symmetric, unit-sum blur kernel."""
    # A cosine starts at its peak and reaches its minimum halfway through.
    samples = np.arange(period)
    target = 0.5 + 0.5 * np.cos(2 * np.pi * samples / period)
    measured = michelson_contrast(image_stripes(target, kernel))

    # Symmetric weights cancel the sine terms of the Fourier response.
    offsets = np.arange(len(kernel)) - len(kernel) // 2
    response = np.sum(kernel * np.cos(2 * np.pi * offsets / period))
    return measured, abs(response)


def main():
    """Repeat Day 2's sweep with sinusoidal stripes instead of square waves."""
    for waves in (0.0, 0.5):
        kernel = line_spread(waves)
        print(f"Defocus: {waves} waves")
        print("Period   Measured   Predicted   Absolute error")
        errors = []
        for period in range(32, 3, -2):
            measured, predicted = compare_contrast(period, kernel)
            error = abs(measured - predicted)
            errors.append(error)
            print(f"{period:6d}   {measured:8.4f}   {predicted:9.4f}   {error:.2e}")
        print(f"Maximum absolute error: {max(errors):.2e}\n")


if __name__ == "__main__":
    main()
