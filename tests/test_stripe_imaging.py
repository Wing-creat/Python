"""Checks for the simplified incoherent stripe-imaging model."""

import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "05_Optics"))

from stripe_imaging import image_stripes, line_spread, michelson_contrast
from stripe_contrast_sweep import contrast_sweep
from sinusoidal_validation import compare_contrast


class StripeImagingTests(unittest.TestCase):
    def test_four_sample_cosine_with_three_point_blur(self):
        # [1, 0.5, 0, 0.5] becomes [0.75, 0.5, 0.25, 0.5].
        measured, predicted = compare_contrast(4, np.array([0.25, 0.5, 0.25]))
        self.assertAlmostEqual(measured, 0.5)
        self.assertAlmostEqual(predicted, 0.5)

    def test_sinusoidal_contrast_matches_prediction_across_sweep(self):
        for waves in (0.0, 0.5):
            kernel = line_spread(waves)
            for period in range(32, 3, -2):
                with self.subTest(waves=waves, period=period):
                    measured, predicted = compare_contrast(period, kernel)
                    self.assertAlmostEqual(measured, predicted, delta=1e-12)

    def test_sweep_reproduces_day_one_contrasts(self):
        periods = [32, 8]
        focused = contrast_sweep(periods, line_spread(0.0))
        defocused = contrast_sweep(periods, line_spread(0.5))
        np.testing.assert_allclose(focused, [0.927, 0.666], atol=0.0005)
        np.testing.assert_allclose(defocused, [0.886, 0.188], atol=0.0005)

    def test_averaging_a_full_six_sample_cycle_removes_contrast(self):
        # Six does not divide the 256-sample window used on Day 1.
        contrast = contrast_sweep([12, 6], np.ones(6) / 6)
        np.testing.assert_allclose(contrast, [1.0, 0.0], atol=1e-12)

    def test_uniform_input_keeps_its_brightness(self):
        kernel = line_spread(0.5)
        self.assertAlmostEqual(float(kernel.sum()), 1.0)
        self.assertTrue(np.all(kernel >= 0))
        np.testing.assert_allclose(image_stripes(np.full(64, 0.4), kernel), 0.4)

    def test_centered_point_kernel_preserves_profile(self):
        profile = np.array([0.0, 0.25, 1.0, 0.5])
        np.testing.assert_allclose(image_stripes(profile, [0, 1, 0]), profile)

    def test_michelson_contrast_for_known_levels(self):
        self.assertAlmostEqual(michelson_contrast(np.array([0.25, 0.75])), 0.5)
        self.assertEqual(michelson_contrast(np.zeros(4)), 0.0)

    def test_defocus_reduces_contrast_for_example_fine_stripes(self):
        profile = (np.arange(256) % 8 < 4).astype(float)
        ideal = michelson_contrast(image_stripes(profile, line_spread(0.0)))
        defocused = michelson_contrast(image_stripes(profile, line_spread(0.5)))
        self.assertGreater(ideal, defocused)
