"""Empirical formula of Krisciunas and Schaefer (1991) for the sky brightness caused by a source (the Moon, or satellite light)."""
import math


def ks91_s10(sol_v, z_fonte, z_alvo, rho, k):
    """Krisciunas and Schaefer (1991), eq. 15: sky brightness (S10) caused by a source.

    sol_v: illuminance of the source outside the atmosphere, in units of that of the Sun in V (magnitude -26.74);
    z_fonte, z_alvo: zenith distances (degrees); rho: scattering angle (degrees); k: extinction (mag per airmass).
    """
    if sol_v <= 0:
        return 0.0
    m = -26.74 - 2.5 * math.log10(sol_v)
    i_fc = 10 ** (-0.4 * (m + 16.57))                                # footcandles
    x = lambda z: (1 - 0.96 * math.sin(math.radians(z)) ** 2) ** -0.5
    f = 10 ** 5.36 * (1.06 + math.cos(math.radians(rho)) ** 2) + 10 ** (6.15 - rho / 40)
    b_nl = f * i_fc * 10 ** (-0.4 * k * x(z_fonte)) * (1 - 10 ** (-0.4 * k * x(z_alvo)))
    v = (20.7233 - math.log(b_nl / 34.08)) / 0.92104                 # nanolamberts -> mag/arcsec²
    return 10 ** (0.4 * (27.782 - v))
