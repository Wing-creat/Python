# Introductory Computational-Optics Studies

This folder contains a Fourier-optics learning sequence, a simulated beam-alignment
extension, a spectrometer-calibration exercise, and a stripe-imaging study. The Fourier-optics
sequence asks how an aperture and simple wavefront errors affect a far-field
diffraction pattern, then checks numerical stability and agreement with Airy theory.

It is a learning project, not a model of NIF or a complete laser system.

## Main Question

How do aperture shape, defocus, and wavefront tilt change the far-field intensity pattern of coherent light?

The numerical model follows this sequence:

```text
aperture field -> phase error -> 2D FFT -> |amplitude|^2 -> intensity
```

For a circular aperture of radius `a`, the field is `1` inside the aperture and `0` outside it. Two simple phase models are used:

```text
defocus phase = 2 * pi * defocus_waves * (radius / a)^2
tilt phase    = 2 * pi * tilt_waves * x / (2 * a)
```

The calculations use normalized coordinates, so the plots show spatial-frequency samples rather than physical detector distances or angles.

## Study Sequence

| File | Question | Main output |
| --- | --- | --- |
| `fourier_optics.py` | What reusable calculations are needed? | Coordinate grids, aperture fields, phase errors, and FFT intensity |
| `diffraction_study.py` | What does ideal circular-aperture diffraction look like? | Two-dimensional pattern and center cross-section |
| `defocus_study.py` | How does one defocus value change the pattern? | Ideal and defocused patterns on the same intensity scale |
| `defocus_sweep.py` | How quickly does peak intensity fall as defocus grows? | Relative peak intensity from `0.0` to `1.0` wave |
| `tilt_study.py` | Does every phase error blur the pattern? | Beam-pointing shift caused by a linear phase ramp |
| `grid_convergence_study.py` | Is the reported defocus result dependent on grid size? | Peak intensity across five numerical resolutions |
| `airy_validation.py` | Does the ideal FFT result agree with independent theory? | Airy comparison and absolute error versus grid size |
| `beam_alignment.py` | Can beam position be measured before adding feedback? | Noise-free tilt-to-centroid calibration |
| `beam_noise_study.py` | How does measurement noise change repeated beam readings? | Centroid distributions at three noise levels |
| `beam_feedback_control.py` | Can simple feedback reduce a noisy beam-position error? | Position and tilt histories during one alignment run |
| `beam_gain_noise_study.py` | How do gain and measurement noise affect control? | RMS error, settling step, and representative histories |
| `beam_control_validation.py` | Do the RMS trends persist across random seeds? | Mean RMS and sample spread from five repeatable trials |
| `spectrometer_calibration.py` | How can detector pixels be converted to wavelength? | Linear fit, residuals, and an unknown-line estimate |
| `stripe_imaging.py` | How does defocus affect visible detail? | Simulated stripe images and contrast values |
| `stripe_contrast_sweep.py` | Which stripe spacing loses the most contrast? | Two contrast curves across 15 spatial frequencies |
| `sinusoidal_validation.py` | Can the blur kernel predict sinusoidal contrast? | Measured and predicted contrast with absolute errors |

## Key Results

| Experiment | Result |
| --- | --- |
| Ideal circular aperture | Bright central diffraction feature with weaker surrounding rings |
| `0.5` waves of defocus | Peak intensity falls to about `0.405` of the ideal peak |
| `1.0` wave of defocus | Peak intensity falls to about `0.049` of the ideal peak |
| `2.0` waves of tilt | Peak moves by `6` simulation pixels while retaining about `0.979` relative peak intensity |
| Beam-position calibration | Centroid changes by about `2.843` detector pixels per wave of tilt from `-2.0` to `2.0` waves |
| Repeated noisy measurements | Larger input noise produces a wider distribution while the average remains close to the true position |
| Proportional beam alignment | One example reduces the absolute true position from `4.2640` to `0.0379` detector pixels in 15 recorded steps |
| Gain and noise comparison | Larger gain responds faster without noise but produces more residual motion when measurements are noisy |
| Multi-seed control validation | Five repeatable trials confirm that high gain produces more RMS position error under both tested noise levels |
| Grid refinement | The `0.5`-wave result changes by only `0.000084` from `257 × 257` to `513 × 513` |
| Spectrometer calibration | Example reference lines give an RMSE of about `0.0848 nm` and estimate pixel `716` as `518.99 nm` |
| [Stripe imaging](#stripe-imaging-day-4) | Of 15 square-wave periods, 10 samples per cycle gave the largest absolute contrast loss at 0.5 waves of defocus. |

These results show that defocus and tilt have different signatures. Defocus spreads light and lowers the peak, while tilt mainly shifts the location of the pattern.

## Run the Studies

Run the scripts from the repository root so the figures are saved in `assets/`:

```bash
python3 05_Optics/diffraction_study.py
python3 05_Optics/defocus_study.py
python3 05_Optics/defocus_sweep.py
python3 05_Optics/tilt_study.py
python3 05_Optics/grid_convergence_study.py
python3 05_Optics/airy_validation.py
python3 05_Optics/beam_alignment.py
python3 05_Optics/beam_noise_study.py
python3 05_Optics/beam_feedback_control.py
python3 05_Optics/beam_gain_noise_study.py
python3 05_Optics/beam_control_validation.py
python3 05_Optics/spectrometer_calibration.py
python3 05_Optics/stripe_imaging.py
python3 05_Optics/stripe_contrast_sweep.py
python3 05_Optics/sinusoidal_validation.py
```

Run the automated tests with:

```bash
python3 -m unittest discover -s tests -v
```

## What the Tests Check

The tests verify several physical and numerical expectations:

- the aperture and ideal diffraction pattern are centered and symmetric;
- a larger aperture produces a narrower central diffraction feature;
- zero defocus and zero tilt recover the original aperture field;
- phase errors preserve the aperture amplitude;
- defocus lowers the far-field peak;
- positive and negative tilt move the peak in opposite directions;
- a finite detector window measures centered and tilted beam centroids;
- the noise-free beam position changes in the expected direction as tilt grows;
- a moderate proportional gain reduces a noise-free initial beam offset;
- a fixed random seed reproduces the same noisy control history;
- RMS error uses only the stated steady-state window;
- settling requires the beam to remain inside the stated tolerance;
- repeated random seeds preserve the main gain-and-noise conclusion;
- finer grids produce a more stable defocus result;
- a known linear pixel-to-wavelength relationship is recovered correctly;
- calibration residuals use the stated `known - fitted` sign convention;
- the stripe sweep reproduces the two original examples;
- sinusoidal contrast agrees with a hand calculation and the kernel response;
- the plotting tests check that figures can be saved.

## Spectrometer Wavelength Calibration

This separate optics exercise models a common laboratory task: converting a
spectral peak's detector position into wavelength. Five example reference
lines are fitted with a linear equation:

```text
wavelength_nm = slope * pixel + intercept
```

The values are teaching data, not measurements collected by the student. The
fit gives a slope of about `0.249951 nm/pixel`, an intercept of about
`340.022952 nm`, and a calibration RMSE of `0.0848 nm`. Using that equation,
an example unknown peak at pixel `716` is estimated as `518.99 nm`.

The lower panel shows signed residuals:

```text
residual = known wavelength - fitted wavelength
```

![Example spectrometer wavelength calibration](../assets/spectrometer_calibration.png)

This exercise assumes the pixel-to-wavelength relationship is linear across
the displayed detector range. A real calibration would use measured reference
lines, include measurement uncertainty, and check whether a higher-order model
is justified. Peak detection and instrument resolution are outside this small
study.

## Active Alignment: Day One Baseline

The first active-alignment milestone adds a measurement before adding a
controller. For each horizontal wavefront tilt, the script calculates the FFT
intensity and measures its intensity-weighted horizontal centroid inside a
centered `61 × 61` detector window:

```text
x_centroid = sum(x_pixel * intensity) / sum(intensity)
```

Position is reported in detector pixels because this normalized model does not
define a physical detector distance. Seventeen tilt values from `-2.0` to
`2.0` waves produce a nearly linear calibration with a fitted slope of about
`2.8427 detector pixels per wave`. The zero-tilt position is numerically zero.

![Noise-free beam tilt calibration](../assets/beam_tilt_calibration.png)

This is intentionally only the sensor baseline. Measurement noise and the
proportional feedback loop will be added in later milestones, after confirming
that the noise-free measurement behaves predictably.

## Active Alignment: Day Two Measurement Noise

Day Two keeps the true optical pattern unchanged and adds zero-mean Gaussian
uncertainty to the measured centroid:

```text
x_measured = x_true + noise
noise ~ Normal(0, sigma^2)
```

This is a simple detector-position model. It represents uncertainty after the
centroid has been calculated; it is not a model of photon noise or individual
camera pixels. A fixed random seed makes the experiment repeatable.

For a `1.0`-wave tilt, the noise-free position is about `2.8428` detector
pixels. Each case below uses 500 repeated measurements:

| Input noise σ (pixels) | Measured mean (pixels) | Measured sample σ (pixels) |
| ---: | ---: | ---: |
| 0.05 | 2.8422 | 0.0480 |
| 0.20 | 2.8402 | 0.1920 |
| 0.50 | 2.8363 | 0.4800 |

The measured spreads are close to their requested noise levels. Their small
differences are expected from a finite random sample. More noise increases
measurement uncertainty, but it does not create a large systematic shift in
the average reading in this zero-mean model.

![Repeated beam measurements with Gaussian noise](../assets/beam_noise_distributions.png)

Day Three uses these noisy readings as the input to a simple proportional
alignment controller.

## Active Alignment: Day Three Proportional Feedback

Day Three closes the loop. At each recorded step, the script calculates the
true centroid with the existing FFT model, adds one noisy sensor reading, and
uses that reading to update the horizontal wavefront tilt:

```text
tilt_next = tilt_current - gain * measured_position
```

The gain therefore has units of `waves per detector pixel`. The example uses
an initial tilt of `1.50 waves`, a gain of `0.20 waves per detector pixel`, a
measurement-noise standard deviation of `0.05 detector pixel`, and a fixed
random seed. It records 15 states, including the initial condition.

In this one run, the true beam position changes from `4.2640` detector pixels
to `-0.0379` detector pixels. The small motion near zero comes from responding
to noisy measurements; this is not evidence that the same gain is best for
every noise level.

![Proportional beam alignment history](../assets/beam_feedback_control.png)

This milestone demonstrates the feedback idea with one moderate gain. Day Four
below compares gains and noise levels and introduces RMS position error and
settling time as a separate experiment.

## Active Alignment: Day Four Gain and Noise Study

Day Four compares three controller gains and three measurement-noise levels.
Every case starts at `1.50 waves` of tilt, records 40 states, and uses the same
random seed. Two simple metrics make the comparison quantitative:

```text
steady-state RMS = sqrt(mean(true_position^2 over the final 10 states))
settling step = first step after which |true_position| stays <= 0.10 pixel
```

If the position does not remain inside that band, the table reports
`not settled`.

| Gain (waves/pixel) | Noise σ (pixels) | RMS error (pixels) | Settling step |
| ---: | ---: | ---: | ---: |
| 0.05 | 0.00 | 0.0259 | 25 |
| 0.05 | 0.05 | 0.0167 | 25 |
| 0.05 | 0.20 | 0.0272 | 24 |
| 0.20 | 0.00 | 0.0000 | 5 |
| 0.20 | 0.05 | 0.0300 | 6 |
| 0.20 | 0.20 | 0.1200 | not settled |
| 0.50 | 0.00 | 0.0000 | 5 |
| 0.50 | 0.05 | 0.0665 | 32 |
| 0.50 | 0.20 | 0.2661 | not settled |

![Beam gain and noise comparison](../assets/beam_gain_noise_study.png)

The `0.05` gain is slow but reacts less strongly to noisy readings. The `0.20`
gain reaches the settling band much sooner at low noise. The `0.50` gain
alternates around zero and has the largest RMS error when noise is present.
This illustrates a basic control tradeoff: a stronger correction can improve
speed while also amplifying measurement noise.

These values come from one fixed, repeatable noise sequence rather than an
average of many random trials, so every row should not be interpreted as a
universal monotonic trend. Day Five below checks whether the main conclusion
persists across several random seeds.

## Active Alignment: Day Five Multi-Seed Validation

The final optical milestone repeats the noisy cases with random seeds `1`
through `5`. Every run still starts at `1.50 waves`, records 40 states, and
calculates RMS from the final 10 true-position values. The table reports the
mean RMS and sample standard deviation across the five runs:

| Gain (waves/pixel) | Noise σ (pixels) | Mean RMS (pixels) | Sample σ (pixels) |
| ---: | ---: | ---: | ---: |
| 0.05 | 0.05 | 0.0323 | 0.0110 |
| 0.05 | 0.20 | 0.0631 | 0.0346 |
| 0.20 | 0.05 | 0.0315 | 0.0024 |
| 0.20 | 0.20 | 0.1261 | 0.0095 |
| 0.50 | 0.05 | 0.0806 | 0.0206 |
| 0.50 | 0.20 | 0.3227 | 0.0825 |

![Beam-control multi-seed validation](../assets/beam_control_validation.png)

The exact RMS value changes with the random sequence, but two conclusions are
consistent across these trials: stronger measurement noise raises the average
position error, and the `0.50` gain produces more RMS error than the `0.20`
gain at both tested noise levels. The `0.05` and `0.20` gains have similar
average error at low noise, but Day Four showed that `0.20` settles much sooner.

Five seeds are enough for a small reproducibility check, not a precise
statistical study. Together, Days One through Five demonstrate measurement,
noise, feedback, parameter comparison, and repeatability without claiming a
laboratory-grade alignment system. The active optical alignment case study is
now complete; the broader project can next apply the same learning sequence to
two-link robotic-arm trajectory tracking.

## Validation Against the Airy Pattern

The original convergence study checks stability of a defocused peak. This
additional experiment compares the ideal circular aperture with an independent
analytical solution, under uniform coherent illumination and zero phase error:

```text
u = 2*pi*a*f
I(f)/I(0) = (2*J1(u)/u)**2
I(0)/I(0) = 1
```

Here `a` is aperture radius and `f` is spatial frequency in cycles per coordinate
unit. `J1` is the first-order Bessel function, evaluated using
[SciPy's j1](https://docs.scipy.org/doc/scipy/reference/generated/scipy.special.j1.html).
The circular-aperture result is described in Goodman's
[Introduction to Fourier Optics, section 4.3.2](https://neurophysics.ucsd.edu/courses/physics_4L/Introduction%20to%20Fourier%20Optics.pdf).
The first dark ring occurs at `u ≈ 3.831706`.

Install the updated requirements in an active virtual environment before running:

```bash
python -m pip install -r requirements.txt
python 05_Optics/airy_validation.py
python -m unittest discover -s tests -p 'test_airy_validation.py'
```

The experiment fixes the coordinate span at `L=2.0` and radius at `a=0.35`.
Because the existing grid includes both endpoints, its spacing is `L/(N-1)`.
Each aperture is zero-padded to `M=4*(N-1)` samples per side, giving the same
frequency spacing `1/(M*spacing)=0.125` on every grid. Zero-padding samples the
transform more densely; only increasing `N` refines the aperture boundary.

Errors use the central horizontal cross-section at the same 97 frequency
points in `[-6, 6]`. Both curves have unit central intensity. We calculate
`RMSE = sqrt(mean((FFT - theory)**2))` and `max(abs(FFT - theory))`.
These are absolute errors in normalized intensity, not pointwise percentage
errors, which would be undefined at theoretical dark rings.

| Aperture grid N | RMSE | Maximum absolute error |
| --- | --- | --- |
| 33 | 3.619318e-3 | 9.327582e-3 |
| 65 | 2.286820e-3 | 5.853074e-3 |
| 129 | 4.253615e-4 | 9.635404e-4 |
| 257 | 1.763124e-4 | 3.864315e-4 |
| 513 | 6.154981e-5 | 1.728819e-4 |

![Airy theory and FFT cross-sections](../assets/airy_comparison.png)
![Error against Airy theory](../assets/airy_grid_error.png)

For these grids, RMSE decreases by about 59 times from the coarsest to finest
grid. The staircase approximation to the circular boundary contributes to the
remaining error. Other grid choices need not decrease monotonically, and this
experiment does not establish a particular convergence order. The tests check
the theoretical center and first zero, shared frequency coordinates, and
coarse-to-fine agreement without requiring every refinement to improve.

This validates the normalized ideal center slice over the chosen frequency
range. It does not independently validate absolute optical power, the entire
2D field, or the defocus and tilt models.

## Limitations

- The model uses scalar Fraunhofer diffraction.
- Coordinates and spatial-frequency axes are normalized.
- The source is treated as ideal, coherent, and monochromatic.
- Defocus and tilt are simplified phase functions rather than measured optical surfaces.
- The model does not include lenses, propagation distance, polarization, photon-level camera noise, or actuator limits.
- The controller is one-dimensional proportional feedback, not a model of a complete optical-alignment system.
- The multi-seed validation uses five simulated noise sequences, not experimental detector data.

The most important lesson from this project was not only how to generate a diffraction plot, but how to compare cases fairly, vary one parameter at a time, test expected behavior, and check numerical convergence.

## Stripe Imaging: Day 1

How much contrast does the same defocus remove from coarse and fine detail?
For this separate, simplified incoherent imaging model, the diffraction
intensity of a point acts as a blur kernel ([MIT optics notes](https://ocw.mit.edu/courses/2-71-optics-spring-2014/ecd8b4c1c7717a31e961837de299879b_MIT2_71S14_lec25_notes.pdf#page=8)).
The stripes are constant vertically, so summing the 2D point-spread function
along that direction gives a 1D kernel. Each kernel sums to one to preserve
uniform brightness. Convolution wraps at the ends to model a repeating target.

| Stripe period (simulation samples) | Input | In focus | Defocused (0.5 waves) |
| ---: | ---: | ---: | ---: |
| 32 | 1.000 | 0.927 | 0.886 |
| 8 | 1.000 | 0.666 | 0.188 |

Contrast is `(brightest - darkest) / (brightest + darkest)`. All panels use
the same brightness scale. In this example, the finer pattern loses more
contrast with defocus. The periods are simulation samples, not calibrated
camera pixels, and the contrast of these square-wave targets is not an MTF
measurement.

![Simulated coarse and fine stripes in focus and with defocus](../assets/stripe_imaging.png)

## Stripe Imaging: Day 2

Do the finest stripes lose the most contrast? I kept the two focus settings
from Day 1 and tested every even period from 32 down to 4 samples. One cycle
contains one bright stripe and one dark stripe of equal width. Repeating a
single complete cycle avoids cutting a stripe at the boundary.

![Contrast of square-wave stripes in focus and with defocus](../assets/stripe_contrast_sweep.png)

Moving right means finer stripes: spatial frequency is `1 / period`.
The largest measured drop was **0.500** at a period of **10 samples**
(0.100 cycles per sample), from 0.795 in focus to 0.295 with defocus.
At 4 samples, even the focused image had only 0.172 contrast. The smaller
gap there reflects two low-contrast images, not sharper detail.

These are square-wave contrast measurements, not an MTF curve.

## Stripe Imaging: Day 3

I replaced the sharp black and white bars with a smooth cosine so each target
contains just one spatial frequency plus a constant background. I kept the
15 periods and both focus settings from Day 2.

1. **Measure:** Blur one cycle of `0.5 + 0.5 cos(2πx / T)` and calculate its
   Michelson contrast. Each even period `T` samples both the peak and trough.
2. **Predict:** Use the kernel weights `h[k]` at offsets `k` from the center.
   For this symmetric, unit-sum kernel and unit input contrast, the predicted
   contrast is `|sum(h[k] cos(2πk / T))|`. This is the magnitude of the
   kernel's Fourier response at that frequency.

| Period (samples) | Defocus (waves) | Measured | Predicted |
| ---: | ---: | ---: | ---: |
| 10 | 0.0 | 0.6379 | 0.6379 |
| 10 | 0.5 | 0.2458 | 0.2458 |

All 30 absolute differences were below the test tolerance of `1e-12`.
Both methods use the same blur kernel, so this checks the calculations,
not how accurately the kernel describes a real lens.

## Stripe Imaging: Day 4

### Key Findings

**The hardest stripes to see were not the ones most affected by defocus.**
On Day 1, the 8-sample stripes lost more contrast than the 32-sample stripes
(`0.478` versus `0.041`). Day 2 showed why I couldn't extend that trend to
every finer pattern. The largest absolute drop was `0.500` at 10 samples
per cycle. At 4 samples, contrast was already low in focus (`0.172`) and
fell to `0.070` with defocus.

On Day 3, I switched to a single spatial frequency at a time. Across 30
sinusoidal cases, the largest absolute difference between the simulated
contrast and the Fourier prediction was about `3.3 × 10⁻¹⁶` in this run.

### Model Limitations

- The stripes repeat indefinitely and stay constant vertically. The model
  leaves out scene edges, sensor noise, and variations in blur across an image.
- I tested even periods from 4 to 32 samples at two focus settings. The
  10-sample result applies to this grid and sweep, not to every camera.
- Both calculations use the same blur kernel. To check a real lens, I would
  need images of a known target and a calibrated image scale.

### What I Learned

I started by asking which stripes looked blurriest. Plotting both curves
helped me separate two questions: how much contrast is left, and how much
did defocus remove? I would keep the in-focus image as a reference in a
camera experiment, because the blurred image alone can't tell me both.
