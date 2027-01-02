# Introductory Astronomy and Mars Oxygen Studies

This folder covers galaxy rotation, stellar radiation, exoplanet transits,
and Mars oxygen.
The transit model uses synthetic data and simple circle geometry.
The Mars studies compare physical speed scales, track an illustrative
enclosed-habitat oxygen inventory, examine production outages, and estimate
a starting stock for a chosen reserve target.
They do not predict atmospheric lifetime or human survival.

## Galaxy Rotation Curves: Day 1

How fast would stars orbit if all the mass of a galaxy were concentrated
at its center? I put 100 billion solar masses at a single point and compared
circular orbits at five radii. This is an example, not a measured galaxy.

For a [point mass](https://galaxiesbook.org/chapters/I-01.-Gravitation_4-Examples-of-spherical-potentials.html),
gravity supplies the acceleration needed for a circular orbit:

$$
\frac{GM}{r^2} = \frac{v^2}{r}
\quad\Rightarrow\quad v = \sqrt{\frac{GM}{r}}.
$$

I used `G = 4.300917 × 10⁻⁶` in kpc (km/s)² per solar mass, so a radius
in kiloparsecs (kpc) gives a speed in km/s. I used the values of `GM_sun`
and `kpc` in the [Astropy constants table](https://docs.astropy.org/en/stable/constants/)
for the conversion. The script itself only needs Python's standard library.

| Radius (kpc) | Circular speed (km/s) |
| ---: | ---: |
| 5 | 293.3 |
| 10 | 207.4 |
| 15 | 169.3 |
| 20 | 146.6 |
| 25 | 131.2 |

From 5 to 20 kpc, the radius quadruples and the speed halves. Choosing a
larger central mass would raise every speed but leave that ratio unchanged.
These are different orbits, not one star slowing down over time.

This model leaves out the distribution of stars and gas. It cannot tell me
whether a galaxy needs dark matter. What would happen if more mass lay
inside each successively larger orbit?

## Galaxy Rotation Curves: Day 2

Does circular speed drop by the same amount for every extra 5 kpc?
I kept the mass fixed at 100 billion solar masses and calculated the speed
every 0.1 kpc from 5 to 25 kpc. The orange dots mark the five Day 1
calculations on the blue curve. Neither the dots nor the line are observations.

![Point-mass rotation curve dropping steeply from 5 to 10 kpc and more slowly from 20 to 25 kpc](../assets/galaxy_rotation.png)

From 5 to 10 kpc the speed drops by about **86 km/s**. From 20 to 25 kpc
it drops by only **15 km/s**. The first step doubles the radius, while the
second adds just 25%. Since speed scales as `1 / sqrt(r)`, the curve gets
less steep but keeps falling toward zero.

Run `python3 06_Astronomy/plot_galaxy_rotation.py` from the repository root.

## Galaxy Rotation Curves: Day 3

Can the same total mass produce a rising rotation curve? I spread the
100 billion solar masses from Day 2 evenly through a sphere of radius
`R = 15 kpc`. I kept the same orbits from 5 to 25 kpc for comparison.

For a [spherical mass distribution](https://galaxiesbook.org/chapters/I-01.-Gravitation_3-Circular-velocity-and-dynamical-time.html),
only the mass inside the orbital radius contributes to the net gravitational
pull. With uniform density, the fraction of mass inside is the fraction of
volume inside. At half the sphere's radius, that's only one eighth.

```text
Inside (r < R):      M(<r) = M_total × (r / R)³
At or beyond R:      M(<r) = M_total
Circular speed:      v = sqrt(G × M(<r) / r)
```

![Enclosed mass and circular speed for a point mass and a uniform sphere. Both models agree from 15 kpc outward.](../assets/galaxy_rotation_comparison.png)

**Figure 1. How the same total mass produces two rotation curves.**
(a) The uniform sphere encloses more mass as the radius grows, up to its
edge at 15 kpc (dotted line). (b) Its circular speed rises in the shaded
region and peaks at the edge. The green segment in each panel shows where
the two models give identical predictions.

- **Inside:** From 5 to 10 kpc, the enclosed mass grows eightfold while
  the radius doubles. The speed therefore doubles, from 56.4 to 112.9 km/s.
  Over the same interval the point-mass speed falls from 293.3 to 207.4 km/s.
- **At and beyond 15 kpc:** Both models enclose the same total mass.
  The curves meet at 169.3 km/s and fall together. From the
  outer speeds alone, I could not tell these two models apart.

The sharp turn at 15 kpc comes from the abrupt edge I chose for the
[uniform sphere](https://galaxiesbook.org/chapters/I-01.-Gravitation_4-Examples-of-spherical-potentials.html).
This is a teaching model, not a fit to a galaxy disk or evidence for dark matter.

Run `python3 06_Astronomy/compare_galaxy_rotation.py` from the repository root.

## Galaxy Rotation Curves: Day 4

Both models from Day 3 predict falling speeds beyond 15 kpc. What does
the outer rotation curve of a real galaxy look like? I plotted all 43
measurements for NGC 3198 without smoothing them or fitting a model.

![NGC 3198 rotation speeds rise rapidly and then stay near 150 km/s. A close-up shows a small dip around 30 kpc.](../assets/ngc3198_rotation.png)

**Figure 2. Observed rotation speeds in NGC 3198.**
(a) Each point shows the speed at a different distance from the galaxy's
center. (b) The same 15 points in the shaded region appear on a narrower
vertical scale. I reused 15 kpc from Day 3 to choose the zoom, not as a
measured edge of NGC 3198.

When the radius doubles from 16.07 to 32.14 kpc, the reported speed
changes from **153 ± 2 to 147 ± 2 km/s**. Across the whole outer region,
the measured values range from 146 to 154 km/s. The curve looks nearly
flat in (a), but (b) shows a small dip near 30 kpc and a gradual recovery.
The plot alone doesn't tell me what mass distribution produces this shape.

**Data:** I copied `R` (kpc), `Vobs` and `e_Vobs` (km/s) from
[SPARC Table 2](https://astroweb.cwru.edu/SPARC/MassModels_Lelli2016c.mrt)
into a [local CSV](data/ngc3198.csv) with units in the column names.
The bars show the reported random errors, which exclude systematic
uncertainty in the galaxy's inclination.
[Lelli, McGaugh & Schombert (2016)](https://doi.org/10.3847/0004-6256/152/6/157)
list the original sources in [Table 1](https://astroweb.cwru.edu/SPARC/SPARC_Lelli2016c.mrt):
Daigle et al. (2006), Begeman et al. (1991) and Begeman (1987).

Run `python3 06_Astronomy/ngc3198_rotation.py` from the repository root.

## Galaxy Rotation Curves: Day 5

If the radius doubles, how much should the speed drop? I used the same
15 outer measurements from Day 4. Instead of assuming NGC 3198 has the
example mass from Day 3, I matched the model to the first of those points:
153 km/s at 16.07 kpc.

For a spherical model with constant enclosed mass, dividing the circular
speed at two radii cancels both `G` and `M`:

$$
v(r) = v_0 \sqrt{\frac{r_0}{r}}.
$$

![NGC 3198 stays near 150 km/s while the fixed-mass model falls to 92 km/s.](../assets/ngc3198_comparison.png)

**Figure 3. Same starting speed, different predictions farther out.**
The first point sets the scale, so agreement there is guaranteed.
The bars show SPARC's random errors on the observations. The orange line
uses the central value of the starting speed, without propagating its error.

| Radius (kpc) | Observed (km/s) | Model (km/s) | Observed − model (km/s) |
| ---: | ---: | ---: | ---: |
| 16.07 | 153 ± 2 | 153.0 | 0.0 |
| 32.14 | 147 ± 2 | 108.2 | 38.8 |
| 44.08 | 149 ± 3 | 92.4 | 56.6 |

At twice the starting radius the model speed drops by **29.3%**, but the
observed speed drops by only **3.9%**. Changing the constant mass would
move the curve up or down without changing that predicted percentage.

This challenges the assumption that the enclosed mass stays constant.
It does not prove the presence of dark matter: I haven't modeled the
gravity of the stellar and gas disks. The next question is how much the
enclosed mass would have to grow under the spherical approximation.

Run `python3 06_Astronomy/compare_ngc3198.py` from the repository root.

## Stellar Radiation: Day 1

How does a star's temperature affect the wavelength where it emits most
strongly? I started with an ideal blackbody and a spectrum measured per
unit wavelength. Wien's displacement law gives the peak directly:

`peak wavelength (nm) = 2,897,772 (nm K) / temperature (K)`

I converted the [NIST wavelength constant](https://physics.nist.gov/cuu/pdf/JPCRD2022CODATA.pdf#page=50)
from meters to nanometers and rounded it to the nearest nm K.

| Temperature (K) | Peak wavelength (nm) |
| ---: | ---: |
| 3,000 | 965.9 |
| 4,500 | 643.9 |
| 5,800 | 499.6 |
| 8,000 | 362.2 |
| 12,000 | 241.5 |

Doubling the temperature halves the peak wavelength. At 5,800 K the peak
is near 500 nm, but the star also emits at other visible wavelengths.
Its apparent color depends on that mix of light and how our eyes respond.

Run `python3 06_Astronomy/stellar_temperature.py` from the repository root.
This first step uses only the Python standard library.

## Stellar Radiation: Day 2

Does the same temperature increase always shift the peak by the same amount?
I plotted Wien's law from 3,000 to 12,000 K in 50 K steps. The orange dots
mark the five examples from Day 1.

![Peak wavelength falls steeply at first and then more gradually as temperature rises](../assets/stellar_temperature.png)

From 3,000 to 4,500 K, the peak shifts by about 322 nm. From 4,500 to
6,000 K, the same 1,500 K increase shifts it by only 161 nm. The curve
flattens because peak wavelength is proportional to `1 / T`.

Each point represents a different temperature. This is not the full
spectrum of a single star.

## Stellar Radiation: Day 3

How much energy does one photon carry at each peak wavelength? I used
`E = hf` from chemistry and `f = c / λ` to connect photon energy to the
blackbody model from Day 1.

For a 5,800 K blackbody, the wavelength spectrum peaks near 499.6 nm.
I converted the unrounded wavelength to meters before calculating the
frequency and energy with the [NIST SI constants](https://www.nist.gov/si-redefinition/definitions-si-base-units).

| Temperature (K) | Peak wavelength (nm) | Energy per photon (J) | Energy per photon (eV) |
| ---: | ---: | ---: | ---: |
| 3,000 | 965.9 | 2.057e-19 | 1.284 |
| 4,500 | 643.9 | 3.085e-19 | 1.925 |
| 5,800 | 499.6 | 3.976e-19 | 2.482 |
| 8,000 | 362.2 | 5.484e-19 | 3.423 |
| 12,000 | 241.5 | 8.226e-19 | 5.134 |

Wien's law gives `λ_peak = b / T`, so `E = hc / λ_peak = hcT / b`.
Doubling the temperature halves the peak wavelength and doubles the
energy of a photon at that wavelength. At a fixed wavelength, though,
a photon has the same energy no matter which star emitted it.
These values are not averages over the whole spectrum.

## Stellar Radiation: Day 4

If a 5,800 K blackbody peaks near 500 nm, how much light does it emit at
other wavelengths? Unlike Day 2, I kept the temperature fixed and varied
the wavelength from 100 to 2,000 nm in 5 nm steps.

![A broad peak near 500 nm with high radiance at both 450 and 650 nm](../assets/blackbody_spectrum.png)

I used the [wavelength form of Planck's law](https://topex.ucsd.edu/rs/radiation.pdf#page=1):

$$
B_\lambda(T) = \frac{2hc^2}{\lambda^5}
\frac{1}{\exp\left(\frac{hc}{\lambda k_B T}\right)-1}
$$

The exponent is Day 3's photon energy divided by $k_B T$, where $k_B$ is
the [Boltzmann constant](https://www.nist.gov/si-redefinition/kelvin/kelvin-boltzmann-constant).
I used meters in the formula and multiplied the result by $10^{-9}$ to
report spectral radiance per nanometer.

| Wavelength | Spectral radiance (W / m² / sr / nm) | Relative to 500 nm |
| ---: | ---: | ---: |
| 450 nm | 26,154.6 | 97.3% |
| 500 nm | 26,882.2 | 100.0% |
| 650 nm | 23,098.9 | 85.9% |

The peak is broad. Even at 650 nm, the radiance is about 86% of the value
at 500 nm. These ratios compare individual wavelengths, not fractions of
total power. The peak alone cannot tell us what color a star looks like.

## Stellar Radiation: Day 5

Can I recover Day 1's peak wavelengths from the shape of each spectrum?
For each temperature, I used Day 4's Planck function from 100 to 2,000 nm
and picked the wavelength with the highest sampled radiance. Only then
did I compare it with Wien's prediction.

![Five normalized spectra with peaks shifting from 966 to 241 nm as temperature rises](../assets/blackbody_comparison.png)

The dots mark the peaks sampled every 1 nm. I divided each curve by its
own maximum to compare shapes and peak positions, not absolute brightness.
The colors identify temperatures, not how the stars would look.

| Temperature (K) | Wien (nm) | Peak, 5 nm step | Absolute error (nm) | Peak, 1 nm step | Absolute error (nm) |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 3,000 | 965.924 | 965 | 0.924 | 966 | 0.076 |
| 4,500 | 643.949 | 645 | 1.051 | 644 | 0.051 |
| 5,800 | 499.616 | 500 | 0.384 | 500 | 0.384 |
| 8,000 | 362.221 | 360 | 2.221 | 362 | 0.221 |
| 12,000 | 241.481 | 240 | 1.481 | 241 | 0.481 |

The largest absolute error fell from **2.221 nm to 0.481 nm**. At 8,000 K,
the finer grid included 362 nm, which the 5 nm grid skipped. At 5,800 K,
both grids picked 500 nm, so the error stayed the same. This checks how
well the sampled model locates a peak, not how well it fits a real star.

## Stellar Radiation: Day 6 Reflection

I started by asking where a star emits most strongly. By Day 5 I had a
second question: **if my code gets the peak right, what else can I trust?**

**What the peak tells me.** In the blackbody model, raising the temperature
from 3,000 to 12,000 K moves the peak of the wavelength spectrum from about
966 to 241 nm. The temperature quadruples, so the peak wavelength falls to
one quarter of its original value. A photon at the new peak carries four
times as much energy (`E = hc / λ`). A 500 nm photon, though, has the same
energy in both spectra.

**What the peak leaves out.** At 5,800 K, the peak is near 500 nm, yet the
radiance at 650 nm is still 85.9% of the value at 500 nm. I would miss that
broad spread if I kept only the peak. To predict what color a star looks
like, I would need to consider the whole visible spectrum and how our eyes
respond to it.

**What I actually tested.** On Day 1 I calculated the peak directly. On
Day 5 I searched each Planck curve from 100 to 2,000 nm without using
Wien's prediction. Across the five temperatures, reducing the step
from 5 to 1 nm cut the largest absolute error from 2.221 to 0.481 nm. At
5,800 K both grids picked 500 nm, so the finer grid made no difference there.
Neither grid could find a peak outside the sampled range.

[Wien's law follows from Planck's law](https://galileo.phys.virginia.edu/classes/252/black_body_radiation.html).
Their agreement checks how well my code locates the peak, not whether a
real star follows the model. Even if I accidentally doubled every radiance
value, the peaks and normalized curves would look identical. That's why
the separate [test of radiance at 500 nm](../tests/test_blackbody_spectrum.py)
matters.

I used no telescope data. To test the blackbody approximation itself, I
would compare the 5,800 K curve with a measured solar spectrum on the same
wavelength grid, normalize both at 500 nm, and look for where their shapes
differ most.

## Exoplanet Transit: Scientific Question

How do planet size and the path across the star change the observed transit
light curve?

## Exoplanet Transit: Simplified Model

The star and planet are represented as circular disks. The planet is opaque,
and the star has uniform brightness. The unobscured stellar flux is normalized
to `1.0`.

For a central transit, the maximum fraction of blocked light is:

```text
transit depth = (planet radius / star radius)^2
```

At any other position, the model calculates the overlapping area of the two
circles. The normalized flux is:

```text
flux = 1 - overlap area / star area
```

The projected separation between the star and planet is modeled as:

```text
separation = sqrt((transit speed * time)^2 + impact parameter^2)
```

Time is measured relative to the middle of the transit. The impact parameter
is the closest projected distance between the two centers. In the example,
the star radius is `1.0`, so the impact-parameter values are also easy to read
as fractions of the stellar radius.

## Exoplanet Transit: Model Assumptions

- The star is a uniformly bright circular disk.
- The planet is an opaque circular disk.
- The planet follows a straight path at constant projected speed.
- The star radius is used as the normalized length scale.
- The light curves are synthetic rather than telescope measurements.

## Files

- `galaxy_rotation.py`: Calculates enclosed mass for a uniform sphere and circular speed for a given enclosed mass. Running it prints the Day 1 point-mass example.
- `plot_galaxy_rotation.py`: Plots the point-mass rotation curve and labels the five Day 1 speeds.
- `compare_galaxy_rotation.py`: Compares enclosed masses and speeds for the point mass and uniform sphere.
- `ngc3198_rotation.py`: Plots the observed speeds and random errors from `data/ngc3198.csv`.
- `compare_ngc3198.py`: Compares the outer speeds with a fixed-mass curve matched to the first outer observation.
- `../tests/test_galaxy_rotation.py`: Checks speed scaling, enclosed mass, invalid inputs, the NGC 3198 data and comparison, and all four PNG outputs.

- `stellar_temperature.py`: Calculates peak wavelengths for five example temperatures.
- `plot_stellar_temperature.py`: Plots the temperature curve and saves `assets/stellar_temperature.png`.
- `photon_energy.py`: Reports single-photon energies at the five peak wavelengths.
- `blackbody_spectrum.py`: Plots a 5,800 K blackbody spectrum and prints three sample radiances.
- `compare_blackbody_spectra.py`: Plots five normalized spectra and reports peak errors for 5 nm and 1 nm sampling.
- `../tests/test_stellar_temperature.py`: Checks the wavelength scale, inverse temperature relationship, invalid inputs, and PNG output.
- `../tests/test_photon_energy.py`: Checks a 500 nm photon, temperature doubling at the peak, and invalid wavelengths.
- `../tests/test_blackbody_spectrum.py`: Checks radiance, normalization, sampled peaks, invalid inputs, and plot output.

- `exoplanet_transit.py`: Contains the reusable geometry, motion, and flux
  calculations.
- `transit_study.py`: Generates the example light curve and parameter
  comparison plots.
- `mars_oxygen_escape.py`: Compares an ideal Mars escape-speed scale with
  molecular oxygen's thermal-speed scale; see the separate Day 1 section below.
- `mars_oxygen_budget.py`: Tracks a simplified enclosed-habitat oxygen inventory;
  see the separate Day 2 section below.
- `mars_oxygen_outage.py`: Compares the Day 2 example with a one-day production
  outage; see the separate Day 3 section below.
- `mars_oxygen_outage_duration.py`: Compares how much oxygen remains after
  outages of different lengths; see Day 4 below.
- `mars_oxygen_reserve.py`: Hand-calculates a starting stock for a chosen
  end-of-outage reserve and checks it with the simulator; see Day 5 below.
- `../tests/test_exoplanet_transit.py`: Tests the physical geometry and input
  validation.
- `../tests/test_transit_study.py`: Tests curve generation, parameter effects,
  and plot output.
- `../tests/test_mars_oxygen_escape.py`: Tests the speed calculations, inputs,
  and plot output.
- `../tests/test_mars_oxygen_budget.py`: Tests daily accounting, storage bounds,
  inputs, and plot output.
- `../tests/test_mars_oxygen_outage.py`: Tests the Day 3 plot output.
- `../tests/test_mars_oxygen_outage_duration.py`: Tests the Day 4 plot output.
- `../tests/test_mars_oxygen_reserve.py`: Checks the reserve calculation against
  the simulator and tests the Day 5 script and plot.

## Run the Study

From the repository root, install the requirements and run:

```bash
pip install -r requirements.txt
python3 06_Astronomy/galaxy_rotation.py
python3 06_Astronomy/plot_galaxy_rotation.py
python3 06_Astronomy/compare_galaxy_rotation.py
python3 06_Astronomy/ngc3198_rotation.py
python3 06_Astronomy/compare_ngc3198.py
python3 06_Astronomy/stellar_temperature.py
python3 06_Astronomy/plot_stellar_temperature.py
python3 06_Astronomy/photon_energy.py
python3 06_Astronomy/blackbody_spectrum.py
python3 06_Astronomy/compare_blackbody_spectra.py
python3 06_Astronomy/exoplanet_transit.py
python3 06_Astronomy/transit_study.py
python3 06_Astronomy/mars_oxygen_escape.py
python3 06_Astronomy/mars_oxygen_budget.py
python3 06_Astronomy/mars_oxygen_outage.py
python3 06_Astronomy/mars_oxygen_outage_duration.py
python3 06_Astronomy/mars_oxygen_reserve.py
```

The plotting scripts save their figures in the root `assets/` directory.

## Exoplanet Transit: Baseline Light Curve

The baseline example uses a star radius of `1.0`, planet radius of `0.1`,
transit speed of `0.5`, and impact parameter of `0.0`. At mid-transit, the
planet blocks 1% of the stellar disk, so the minimum normalized flux is
`0.99`.

The flat bottom appears because the entire planet is in front of the uniformly
bright stellar disk for part of the transit. Only the entrance and exit have
partial circle overlap.

![Synthetic Exoplanet Transit](../assets/exoplanet_transit_light_curve.png)

## Exoplanet Transit: Parameter Comparison

The left panel compares planet radii of `0.05`, `0.10`, and `0.15`. For a
central transit, their minimum flux values are `0.9975`, `0.9900`, and
`0.9775`. A larger planet blocks more of the star and creates a deeper transit.

The right panel keeps the planet radius at `0.1` and compares impact parameters
of `0.0`, `0.6`, and `1.0`. Moving the path toward the edge shortens the
transit. At `1.0`, the planet only crosses the edge of the star, producing a
shallower, rounded light curve.

![Exoplanet Transit Parameter Comparison](../assets/exoplanet_transit_parameter_comparison.png)

## Tests

Run the repository tests from the root:

```bash
python3 -m unittest discover -s tests -v
```

The transit tests check known depths, overlap boundaries, curve symmetry,
parameter effects, invalid inputs, and plot creation. The Mars-oxygen tests
check speed calculations, daily inventory accounting, storage bounds, and
the generated plots.

## Exoplanet Transit: Limitations

This is an introductory educational model. It does not include limb darkening,
measurement noise, curved orbital motion, orbital eccentricity, stellar
variability, real telescope data, or parameter fitting. These omissions keep
the project focused on the geometry that creates a transit light curve.

## Mars Oxygen: Day 1 Speed Comparison

Can an ordinary oxygen molecule move fast enough to escape Mars by thermal
motion alone? As a first step, this script compares two speed scales:

```text
ideal escape speed = sqrt(2 * G * planet mass / radius)
O2 rms speed       = sqrt(3 * k_B * temperature / O2 molecule mass)
```

Mars's approximate mass and mean radius give a **surface** escape speed of
`5.03 km/s`. At an *assumed* gas temperature of `200 K`, the root-mean-square
speed of O2 molecules is `0.395 km/s`, so their ratio is about `12.7`. The
plot varies the assumed temperature from `150 K` to `600 K`; that range is
illustrative, **not** a measured Martian upper-atmosphere temperature series.

![Oxygen thermal speed compared with Mars escape speed](../assets/mars_oxygen_escape.png)

This comparison does **not** calculate an escape fraction, an atmospheric
lifetime, or whether Mars could support breathable air. Gas escapes from high
in an atmosphere, where the escape speed and temperature differ from the
surface values. A speed distribution has a high-speed tail, and sunlight,
chemistry, and solar-wind-driven non-thermal processes also matter. A more
complete answer would require an upper-atmosphere model and source/loss rates.

The Mars mass and radius used here match the earlier
[`escape_velocity.py`](../02_Computational_Physics/escape_velocity.py) exercise.
For comparison, NASA lists Mars's escape speed near `5.03 km/s` and discusses
the need to consider escape from the upper atmosphere, not just the surface:
[NASA Mars Fact Sheet](https://nssdc.gsfc.nasa.gov/planetary/factsheet/marsfact.html?level=1),
[NASA atmospheric-loss overview](https://ntrs.nasa.gov/api/citations/20200003142/downloads/20200003142.pdf).
MAVEN has also observed non-thermal atmospheric loss through
[sputtering](https://science.nasa.gov/missions/maven/nasas-maven-makes-first-observation-of-atmospheric-sputtering-at-mars/).

## Mars Oxygen: Day 2 Habitat Storage Budget

Day 1 asked about oxygen in the *planet's atmosphere*. Day 2 asks a different,
smaller engineering question: if a sealed habitat stores oxygen, how does its
stock change as oxygen is produced, used by a crew, and lost through a leak?

```text
next stock = current stock + production - crew use - leak
crew use   = crew size × use per person
break-even production = crew use + leak
```

The example assumes four people, `1.0 kg` of oxygen use per person per
24-hour day, a fixed `0.1 kg/day` leak, `10 kg` of starting stored oxygen,
and a `20 kg` storage capacity. These are **teaching inputs**, not measured
Mars-habitat requirements. Production is compared at `3.5` and `4.5 kg/day`.
After each day, stock is limited to the range from zero to tank capacity;
any production beyond capacity is treated as unused.

With these inputs, break-even production is `4.1 kg/day`. The lower-rate
scenario reaches zero stored oxygen during day 17, while the higher-rate
scenario ends day 20 at `18.0 kg`. A zero value means the *daily inventory
budget* cannot be met; it does not tell us how long anyone could breathe.

![Illustrative Mars habitat oxygen storage](../assets/mars_oxygen_budget.png)

Run from the repository root:

```bash
python3 06_Astronomy/mars_oxygen_budget.py
```

This model does not calculate cabin pressure, oxygen partial pressure, air
mixing, CO2 removal, real production efficiency, or equipment failures. Its
fixed leak is a mass loss per day, not a pressure-driven leak model. The
point is to make the conservation-of-mass budget visible before adding any
more realistic complications.

## Mars Oxygen: Day 3 One-Day Production Outage

Day 3 keeps the Day 2 teaching inputs and asks what happens if the oxygen
producer stops for just one 24-hour day. The new optional `outage_day` argument
uses day numbers starting at 1; production is zero only on that day. Crew use
and the fixed leak continue, and production returns to `4.5 kg/day` afterward.

The example stops production on day 8. Stored oxygen falls from `12.8 kg` at
the end of day 7 to `8.7 kg` at the end of day 8; without the outage it would
have reached `13.2 kg`. The outage stock then rises again by `0.4 kg/day` and
ends day 20 at `13.5 kg`, compared with `18.0 kg` normally. Its minimum is
`8.7 kg`. Because the two scenarios have the same production after day 8,
their `4.5 kg` gap does not close without extra production or resupply.

![One-day Mars habitat oxygen-production outage](../assets/mars_oxygen_outage.png)

Run from the repository root:

```bash
python3 06_Astronomy/mars_oxygen_outage.py
```

This is still a mass-inventory exercise. It does not predict cabin oxygen
pressure, equipment reliability, or a safe duration for a real crew.

## Mars Oxygen: Day 4 Consecutive Outage Days

Day 4 asks how the same stored-oxygen budget changes if the production outage
starts on day 8 and lasts more than one 24-hour day. The reusable model now
accepts an optional `outage_duration_days`; its default is `1`, so the Day 3
example still means a one-day outage. Production is zero on each outage day,
while crew use and the fixed leak continue.

| Consecutive outage days | Stored oxygen after outage |
| ---: | ---: |
| 1 | 8.7 kg |
| 2 | 4.6 kg |
| 3 | 0.5 kg |
| 4 | 0.0 kg |

The store held `12.8 kg` at the end of day 7. Without production, the daily
budget loses `4.1 kg`, so three days leave just `0.5 kg`. The fourth day
would require more oxygen than remains; the model clamps the inventory to
zero. Zero means the budget cannot be met during that day, **not** that four
days would be a safe real-world outage duration. Even positive inventory does
not establish breathable cabin conditions.

![Stored oxygen after outages of different lengths](../assets/mars_oxygen_outage_duration.png)

Run from the repository root:

```bash
python3 06_Astronomy/mars_oxygen_outage_duration.py
```

## Mars Oxygen: Day 5 Starting Reserve Estimate

Day 4 asked how much oxygen remains after a four-day production outage.
Day 5 reverses the question: how much oxygen must be stored at the start to
finish that outage with a *chosen* `2.0 kg` reserve? This is a bookkeeping
target, **not** a safe breathing threshold.

For the same example, the producer runs normally for seven 24-hour days
before the outage begins on day 8. The daily gain before the outage is
`4.5 - 4.1 = 0.4 kg`, and the daily loss during the outage is `4.1 kg`:

```text
end stock = starting stock + 7 × 0.4 kg - 4 × 4.1 kg
required starting stock = 2.0 kg - 7 × 0.4 kg + 4 × 4.1 kg = 15.6 kg
```

The existing daily simulator independently gives `2.0 kg` at the end when
starting from `15.6 kg`; starting from `15.5 kg` gives `1.9 kg`. Before the
outage, the calculated case peaks at `18.4 kg`, below the `20 kg` storage
capacity. The hand equation assumes stock never hits zero or tank capacity
before the outage ends; outside that range, use the bounded simulation instead.

![Starting oxygen stock and end-of-outage reserve](../assets/mars_oxygen_reserve.png)

Run from the repository root:

```bash
python3 06_Astronomy/mars_oxygen_reserve.py
```

## Mars Oxygen: Day 6 Wrap-Up

The project started with a question about Mars itself, then shifted to a
smaller engineering question about oxygen stored inside a habitat. The models
answer different questions: Day 1 compares speeds, while Days 2–5 track mass
in a tank under fixed teaching assumptions.

| Day | Question | Result in the example |
| --- | --- | --- |
| 1 | How do the two speed scales compare? | Mars's ideal surface escape speed is `5.03 km/s`; the oxygen RMS speed at an assumed `200 K` is `0.395 km/s`. |
| 2 | What production rate balances daily losses? | Crew use plus leakage totals `4.1 kg/day`. |
| 3 | What changes when production stops for one day? | A day-8 outage leaves `4.5 kg` less than normal at the end of the 20-day example. |
| 4 | What if the outage lasts longer? | Starting the outage on day 8 leaves `0.5 kg` after three days and reaches zero on the fourth. |
| 5 | What starting inventory meets a chosen end reserve? | Both the hand calculation and daily simulation give `2.0 kg` after four outage days when starting day 0 with `15.6 kg`. |

The speed comparison does not give an atmospheric escape rate or lifetime.
The habitat model does not track breathable cabin air: it counts stored
oxygen, not oxygen partial pressure or CO2 buildup. A zero inventory can
indicate that the modeled demand was not met; a positive inventory does not
establish crew safety. The `2.0 kg` reserve is a teaching target, not a
life-support requirement.

The main modeling lesson was to use a simple mass balance, change one
assumption at a time, then check the result against a hand calculation where
the assumptions allow it. No additional simulation is needed for this wrap-up.
