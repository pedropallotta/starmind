"""Fórmula empírica de Krisciunas e Schaefer (1991) para o brilho do céu causado por uma fonte (a Lua, ou a luz dos satélites)."""
import math


def ks91_s10(sol_v, z_fonte, z_alvo, rho, k):
    """Krisciunas e Schaefer (1991), eq. 15: brilho do céu (S10) causado por uma fonte.

    sol_v: iluminância da fonte fora da atmosfera, em unidades da do Sol em V (magnitude -26,74);
    z_fonte, z_alvo: distâncias zenitais (graus); rho: ângulo de espalhamento (graus); k: extinção (mag por massa de ar).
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
