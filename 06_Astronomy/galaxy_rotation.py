"""Calculate enclosed mass and circular speed for spherical models."""

import math

G = 4.300917e-6  # kpc (km/s)^2 per solar mass
CENTRAL_MASS_SOLAR = 100_000_000_000  # Example mass, not a measurement
EXAMPLE_RADII_KPC = (5, 10, 15, 20, 25)


def enclosed_mass_solar(radius_kpc, total_mass_solar, sphere_radius_kpc):
    """Mass inside radius_kpc for a sphere with uniform density."""
    if not math.isfinite(radius_kpc) or radius_kpc < 0:
        raise ValueError("Orbital radius must be nonnegative and finite.")
    if not math.isfinite(total_mass_solar) or total_mass_solar <= 0:
        raise ValueError("Total mass must be positive and finite.")
    if not math.isfinite(sphere_radius_kpc) or sphere_radius_kpc <= 0:
        raise ValueError("Sphere radius must be positive and finite.")

    if radius_kpc >= sphere_radius_kpc:
        return total_mass_solar
    # With uniform density, the mass fraction equals the volume fraction.
    return total_mass_solar * (radius_kpc / sphere_radius_kpc) ** 3


def circular_speed_km_s(radius_kpc, mass_solar):
    """Return circular speed in km/s using the enclosed mass in solar masses."""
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
