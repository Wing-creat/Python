"""Compare circular orbit speeds around a fixed point mass."""

import math

G = 4.300917e-6  # kpc (km/s)^2 per solar mass
CENTRAL_MASS_SOLAR = 100_000_000_000  # Example mass, not a measurement
EXAMPLE_RADII_KPC = (5, 10, 15, 20, 25)


def circular_speed_km_s(radius_kpc, mass_solar):
    """Return circular speed in km/s for a radius in kpc and mass in solar masses."""
    if not math.isfinite(radius_kpc) or radius_kpc <= 0:
        raise ValueError("Radius must be positive and finite.")
    if not math.isfinite(mass_solar) or mass_solar <= 0:
        raise ValueError("Mass must be positive and finite.")

    return math.sqrt(G * mass_solar / radius_kpc)


if __name__ == "__main__":
    print(f"Point mass: {CENTRAL_MASS_SOLAR:,} solar masses")
    print("Radius (kpc)   Circular speed (km/s)")
    for radius in EXAMPLE_RADII_KPC:
        speed = circular_speed_km_s(radius, CENTRAL_MASS_SOLAR)
        print(f"{radius:12d}   {speed:21.1f}")
