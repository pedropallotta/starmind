"""Validation of the brightness model against published photometry of Starlink v1.5 satellites.

Data (data/ folder, MIT license, Fankhauser, Tyson and Askari, 2023, The Astronomical Journal, 166, 59):
  - pomenis_observations.csv: 1,174 observations from the Pomenis Observatory (Mount Lemmon, Arizona);
  - solar_array_brdf.csv and chassis_brdf.csv: reflection curves measured in the laboratory (Scatterworks, 532 nm).

The script applies to each observation the same reflection law as Starmind.html (function satPhot): Lambertian diffuse
plate, glass glint with Fresnel and a Beckmann distribution, and diffuse Earthshine with albedo 0.30.
The geometry is that of Starlink v1.5 as described by the authors: chassis facing the nadir (3.64 m²) and a vertical solar
panel, perpendicular to the chassis and facing the Sun (22.68 m²).

Uses only numpy. Usage: python validation.py
"""
import csv
import datetime
import json
import sys
from pathlib import Path

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
AQUI = Path(__file__).resolve().parent
DADOS = AQUI / "data"

RT = 6378.0                      # Earth radius (km), the same as the authors'
LAT, LON = 32.4434, -110.7881    # Mount Lemmon
A_CHASSI, A_PAINEL = 3.64, 22.68 # m²
SOL_V = -26.74                   # V magnitude of the Sun, the same as in Starmind.html
# zero point of the authors: the whole solar flux (1360 W/m²) treated as if it were at 532 nm, in AB magnitude
SOL_LUMOS = -2.5 * np.log10(1360 * 532e-9 / (3.0e8 * 3631e-26))

# parameters of the AI1 model (SAT_PHOT in Starmind.html)
AI1 = dict(rho_painel=0.05, rho_verso=0.2, F0=0.02, m=0.025, rho_corpo=0.3, alb_terra=0.30)


def ler_observacoes():
    linhas = [l for l in (DADOS / "pomenis_observations.csv").read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")]
    rows = list(csv.DictReader(linhas))
    t = np.array([datetime.datetime.fromisoformat(r["observation_time"]).replace(tzinfo=datetime.timezone.utc).timestamp() for r in rows])
    f = lambda k: np.array([float(r[k]) for r in rows])
    return t, f("satellite_height"), f("satellite_altitude"), f("satellite_azimuth"), f("ab_magnitude")


def sol_altaz(t_unix):
    """Altitude and azimuth of the Sun (degrees). Low-precision formulas of the Astronomical Almanac (error of about 0.01°)."""
    n = t_unix / 86400.0 + 2440587.5 - 2451545.0
    L = np.radians((280.460 + 0.9856474 * n) % 360)
    g = np.radians((357.528 + 0.9856003 * n) % 360)
    lam = L + np.radians(1.915) * np.sin(g) + np.radians(0.020) * np.sin(2 * g)
    eps = np.radians(23.439 - 0.0000004 * n)
    ra = np.arctan2(np.cos(eps) * np.sin(lam), np.cos(lam))
    dec = np.arcsin(np.sin(eps) * np.sin(lam))
    H = np.radians((280.46061837 + 360.98564736629 * n + LON) % 360) - ra
    fi = np.radians(LAT)
    alt = np.arcsin(np.sin(fi) * np.sin(dec) + np.cos(fi) * np.cos(dec) * np.cos(H))
    az = np.arctan2(-np.cos(dec) * np.sin(H), np.sin(dec) * np.cos(fi) - np.cos(dec) * np.cos(H) * np.sin(fi))
    return np.degrees(alt), np.degrees(az) % 360


def unit(alt, az):
    """Unit vector in the local east-north-zenith frame."""
    a, z = np.radians(alt), np.radians(az)
    return np.stack([np.cos(a) * np.sin(z), np.cos(a) * np.cos(z), np.sin(a)], axis=-1)


def dot(a, b):
    return np.sum(a * b, axis=-1)


def norm(a):
    return a / np.linalg.norm(a, axis=-1, keepdims=True)


class Geometria:
    def __init__(self, t, h, alt, az):
        d = unit(alt, az)                                                     # observer -> satellite
        self.dist = -RT * np.sin(np.radians(alt)) + np.sqrt((RT + h) ** 2 - (RT * np.cos(np.radians(alt))) ** 2)   # km
        P = np.array([0.0, 0.0, RT]) + self.dist[:, None] * d                 # satellite, with origin at the center of the Earth
        self.r = np.linalg.norm(P, axis=-1)
        self.up = P / self.r[:, None]
        self.v = -d                                                           # satellite -> observer
        self.sol_alt, self.sol_az = sol_altaz(t)
        self.s = unit(self.sol_alt, self.sol_az)                              # satellite -> Sun
        self.mu0 = dot(self.up, self.s)
        self.sol_no_limbo = np.degrees(np.arccos(np.clip(-self.mu0, -1, 1)) - np.arcsin(RT / self.r))   # Sun above (+) the limb
        self.fase = np.degrees(np.arccos(np.clip(dot(self.s, self.v), -1, 1)))
        self.n_chassi = -self.up
        self.n_painel = norm(self.s - self.mu0[:, None] * self.up)            # horizontal, towards the Sun
        # Earthshine on each face (irradiance in solar units, for albedo 1): computed once
        self.E_frente = self._luz_da_terra(self.n_painel)
        self.E_verso = self._luz_da_terra(-self.n_painel)
        self.E_chassi = self._luz_da_terra(self.n_chassi)

    def _luz_da_terra(self, n, n_eta=32, n_psi=64, bloco=200):
        """Irradiance that the sunlit Earth (Lambertian surface, albedo 1) sends to a plate with normal n,
        in units of the solar irradiance. Integrates over the cap of the Earth seen from the satellite."""
        x = (np.arange(n_eta) + 0.5) / n_eta
        psi = (np.arange(n_psi) + 0.5) / n_psi * 2 * np.pi
        out = np.zeros(self.r.size)
        for a in range(0, self.r.size, bloco):
            k = slice(a, a + bloco)
            r, up, s, nn = self.r[k], self.up[k], self.s[k], n[k]
            eta_max = np.arcsin(RT / r)                                        # half-angle of the Earth seen from the satellite
            nad = -up
            e1 = norm(np.cross(nad, np.array([1.0, 0.0, 0.0])))
            e2 = np.cross(nad, e1)
            eta = eta_max[:, None] * x[None, :]
            dw = np.sin(eta) * eta_max[:, None] / n_eta * 2 * np.pi / n_psi    # solid angle of each element
            ce, se = np.cos(eta)[:, :, None, None], np.sin(eta)[:, :, None, None]
            l = (ce * nad[:, None, None, :]                                    # satellite -> point on the Earth
                 + se * (np.cos(psi)[None, None, :, None] * e1[:, None, None, :] + np.sin(psi)[None, None, :, None] * e2[:, None, None, :]))
            rr = r[:, None, None]
            b = -rr * ce[..., 0]                                               # P·l = -r cos(eta)
            kk = -b - np.sqrt(np.maximum(b * b - (rr * rr - RT * RT), 0.0))    # distance to the surface
            Q = up[:, None, None, :] * rr[..., None] + kk[..., None] * l
            mu_sol = np.maximum(dot(Q / RT, s[:, None, None, :]), 0.0)         # cosine of the Sun at the surface point
            out[k] = np.sum(mu_sol / np.pi * dw[:, :, None] * np.maximum(dot(l, nn[:, None, None, :]), 0.0), axis=(1, 2))
        return out


def fase_esfera(cos_fase):
    al = np.arccos(np.clip(cos_fase, -1, 1))
    return (2 / (3 * np.pi)) * (np.sin(al) + (np.pi - al) * np.cos(al))


def esfera(G, rho_area):
    """Diffuse sphere: the model used as reference by the authors and by Boley, Lawler and Rein (2026)."""
    return rho_area / np.pi * fase_esfera(dot(G.s, G.v))


def placa_lambert(G, n, rho, area, E_terra, alb_terra):
    cs, cv = np.maximum(dot(n, G.s), 0), np.maximum(dot(n, G.v), 0)
    I = rho * area * cs * cv / np.pi
    if E_terra is not None:
        I = I + rho * area * alb_terra * E_terra * cv / np.pi
    return I


def vidro(G, n, area, F0, m):
    """Specular glint: Beckmann microfacets and Schlick Fresnel, as in satPhot (I = A F D / 4)."""
    h = norm(G.s + G.v)
    ch2 = np.maximum(dot(n, h) ** 2, 1e-4)
    D = np.exp(-(1 - ch2) / (ch2 * m * m)) / (np.pi * m * m * ch2 * ch2)
    F = F0 + (1 - F0) * (1 - np.clip(dot(h, G.s), 0, 1)) ** 5
    return np.where((dot(n, G.s) > 0) & (dot(n, G.v) > 0), area * F * D / 4, 0.0)


def modelo_starmind(G, rho_painel, rho_verso, F0, m, rho_corpo, alb_terra, com_terra=True, partes=False):
    """The reflection law of Starmind.html applied to the Starlink v1.5 geometry."""
    frente = placa_lambert(G, G.n_painel, rho_painel, A_PAINEL, G.E_frente if com_terra else None, alb_terra)
    espelho = vidro(G, G.n_painel, A_PAINEL, F0, m)
    verso = rho_verso * A_PAINEL * alb_terra * G.E_verso * np.maximum(-dot(G.n_painel, G.v), 0) / np.pi if com_terra else 0 * frente
    chassi = placa_lambert(G, G.n_chassi, rho_corpo, A_CHASSI, G.E_chassi if com_terra else None, alb_terra)
    if partes:
        return dict(frente=frente, espelho=espelho, verso=verso, chassi=chassi)
    return frente + espelho + verso + chassi


def binomial(B, C, d, l1):
    """Binomial model of Greynolds, as in the Lumos-Sat library of the authors (fit to the laboratory curves)."""
    B, C = np.array(B), np.array(C)

    def f(i, n, o):
        r = 2 * dot(i, n)[:, None] * n - i
        rho = o - dot(o, n)[:, None] * n
        rho0 = r - dot(r, n)[:, None] * n
        D = np.linalg.norm(rho - rho0, axis=-1)
        V = dot(rho, rho0)
        logf = 0.0
        for k in range(B.shape[0]):
            t1 = sum(B[k, j] * D ** j for j in range(B.shape[1]))
            t2 = sum(C[k, j] * np.log10(1 + d ** (j + l1) * D ** 2) for j in range(C.shape[1]))
            logf = logf + (t1 + 0.5 * t2) * V ** k
        return np.where((dot(i, n) < 0) | (dot(o, n) < 0), 0.0, 10 ** logf)
    return f


def modelo_laboratorio(G):
    """Model of the authors with the laboratory curves (coefficients from their starlink_v1p5.py file), without Earthshine."""
    f_ch = binomial([[3.34, -98.085]], [[-999.999, 867.538, 1000., 1000., -731.248, 618.552, -294.054, 269.248, -144.853, 75.196]], 3.0, -5)
    f_pa = binomial([[0.534, -20.409]], [[-527.765, 1000., -676.579, 430.596, -175.806, 57.879]], 3.0, -3)
    I = 0.0
    for n, f, a in ((G.n_chassi, f_ch, 3.65), (G.n_painel, f_pa, 22.0)):
        I = I + a * f(G.s, n, G.v) * np.maximum(dot(n, G.s), 0) * np.maximum(dot(n, G.v), 0)
    return I


def phong(Kd, Ks, n_exp):
    def f(i, n, o):
        r = 2 * dot(i, n)[:, None] * n - i
        c = np.clip(dot(r, o), 0, 1)
        return np.where((dot(i, n) < 0) | (dot(o, n) < 0), 0.0, Kd / np.pi + Ks * (n_exp + 2) / (2 * np.pi) * c ** n_exp)
    return f


def modelo_ajustado_dos_autores(G):
    """Empirical model of the authors: two 1 m² surfaces with Phong curves fitted to the observations (6 parameters)."""
    I = 0.0
    for n, f in ((G.n_chassi, phong(0.34, 0.40, 8.9)), (G.n_painel, phong(0.15, 0.25, 0.26))):
        I = I + f(G.s, n, G.v) * np.maximum(dot(n, G.s), 0) * np.maximum(dot(n, G.v), 0)
    return I


def magnitude(I, G, sol):
    """I in m² per unit of solar irradiance; distance in km."""
    return sol - 2.5 * np.log10(np.maximum(I, 1e-12) / (G.dist * 1000.0) ** 2)


def estatistica(mod, obs):
    """vies = mean of (model − observed): negative when the model is brighter than observed.
    r = Pearson correlation; qui2 = mean of (model − observed)² / observed, the statistic used by the authors."""
    mod = np.minimum(mod, 12.5)                                                # same cut as the authors for near-zero brightness
    d = mod - obs
    return dict(n=int(d.size), vies=round(float(np.mean(d)), 3), mediana=round(float(np.median(d)), 3),
                desvio=round(float(np.std(d)), 3), rms=round(float(np.sqrt(np.mean(d * d))), 3),
                r=round(float(np.corrcoef(mod, obs)[0, 1]), 2), qui2=round(float(np.mean(d * d / obs)), 2))


def ajustar(f, a, b, passos=60):
    """Minimum of f(x) on a logarithmic scale between a and b (grid search refined twice)."""
    for _ in range(3):
        xs = np.geomspace(a, b, passos)
        ys = [f(x) for x in xs]
        k = int(np.argmin(ys))
        a, b = xs[max(k - 1, 0)], xs[min(k + 1, passos - 1)]
    return float(xs[k]), float(ys[k])


def main():
    t, h, alt, az, obs = ler_observacoes()
    G = Geometria(t, h, alt, az)
    ok = G.sol_no_limbo > 0                                                    # sunlit according to the simple geometry
    res = {"observacoes": int(obs.size), "iluminadas_no_modelo": int(ok.sum()),
           "faixas": {"altura_do_satelite_km": [float(h.min()), float(h.max())], "elevacao_graus": [float(alt.min()), float(alt.max())],
                      "distancia_km": [float(G.dist.min()), float(G.dist.max())], "fase_graus": [float(G.fase.min()), float(G.fase.max())],
                      "altura_do_sol_graus": [float(G.sol_alt.min()), float(G.sol_alt.max())], "magnitude_observada": [float(obs.min()), float(obs.max())]},
           "frente_do_painel_visivel": int((dot(G.n_painel, G.v) > 0).sum()), "modelos": {}}
    print(f"{obs.size} observações; {ok.sum()} iluminadas; frente do painel visível em {res['frente_do_painel_visivel']}")
    print("faixas:", {k: [round(x, 1) for x in v] for k, v in res["faixas"].items()})
    M = res["modelos"]

    # 1. implementation check: sphere fitted with the zero point of the authors (they obtain 0.649 and rms 1.178)
    x, y = ajustar(lambda ra: float(np.sqrt(np.mean((magnitude(esfera(G, ra), G, SOL_LUMOS) - obs) ** 2))), 0.05, 20)
    M["esfera ajustada, ponto zero dos autores"] = dict(rho_area_m2=round(x, 3), **estatistica(magnitude(esfera(G, x), G, SOL_LUMOS), obs))
    # 2. sphere fitted with the V magnitude of the Sun
    x, y = ajustar(lambda ra: float(np.sqrt(np.mean((magnitude(esfera(G, ra), G, SOL_V) - obs) ** 2))), 0.05, 20)
    M["esfera ajustada"] = dict(rho_area_m2=round(x, 3), **estatistica(magnitude(esfera(G, x), G, SOL_V), obs))
    # 3. model of the authors with the laboratory curves
    M["curvas de laboratório (modelo dos autores), ponto zero dos autores"] = estatistica(magnitude(modelo_laboratorio(G), G, SOL_LUMOS), obs)
    M["curvas de laboratório (modelo dos autores)"] = estatistica(magnitude(modelo_laboratorio(G), G, SOL_V), obs)
    # check: empirical model of the authors, with 6 fitted parameters (they obtain rms 0.762 and r = 0.68)
    M["Phong ajustado pelos autores (6 parâmetros), ponto zero dos autores"] = estatistica(magnitude(modelo_ajustado_dos_autores(G), G, SOL_LUMOS), obs)
    # 4. Starmind reflection law with the AI1 parameters, without any fitting
    M["lei do Starmind, parâmetros do AI1, sem ajuste"] = estatistica(magnitude(modelo_starmind(G, **AI1), G, SOL_V), obs)
    M["lei do Starmind, parâmetros do AI1, sem luz da Terra"] = estatistica(magnitude(modelo_starmind(G, **AI1, com_terra=False), G, SOL_V), obs)
    # 5. the same law, with one fitted parameter: the diffuse albedo of the panel
    p = dict(AI1)

    def erro(rho):
        p["rho_painel"] = rho
        return float(np.sqrt(np.mean((magnitude(modelo_starmind(G, **p), G, SOL_V) - obs) ** 2)))
    x, y = ajustar(erro, 0.002, 0.5)
    p["rho_painel"] = x
    M["lei do Starmind, albedo do painel ajustado"] = dict(rho_painel=round(x, 4), **estatistica(magnitude(modelo_starmind(G, **p), G, SOL_V), obs))
    # 6. two fitted parameters: albedos of the panel and of the chassis
    melhor = (9, None, None)
    for rc in np.geomspace(0.01, 1.0, 25):
        p2 = dict(AI1, rho_corpo=rc)

        def erro2(rho):
            p2["rho_painel"] = rho
            return float(np.sqrt(np.mean((magnitude(modelo_starmind(G, **p2), G, SOL_V) - obs) ** 2)))
        x2, y2 = ajustar(erro2, 0.002, 0.5, 30)
        if y2 < melhor[0]:
            melhor = (y2, x2, rc)
    p2 = dict(AI1, rho_painel=melhor[1], rho_corpo=melhor[2])
    M["lei do Starmind, albedos do painel e do chassi ajustados"] = dict(rho_painel=round(melhor[1], 4), rho_chassi=round(float(melhor[2]), 3),
                                                                        **estatistica(magnitude(modelo_starmind(G, **p2), G, SOL_V), obs))
    for nome, e in M.items():
        print(f"{nome:68s} {e}")

    # residual of the unfitted model by phase-angle bin
    mod = magnitude(modelo_starmind(G, **AI1), G, SOL_V)
    partes = modelo_starmind(G, **AI1, partes=True)
    tot = sum(partes.values())
    res["parcelas_medias_do_modelo_sem_ajuste"] = {k: round(float(np.mean(v / tot)), 3) for k, v in partes.items()}
    print("parcela média de cada superfície no brilho previsto:", res["parcelas_medias_do_modelo_sem_ajuste"])
    res["residuo_por_fase"] = []
    for a, b in ((0, 45), (45, 60), (60, 75), (75, 90), (90, 105), (105, 120), (120, 180)):
        k = (G.fase >= a) & (G.fase < b)
        if k.sum() >= 5:
            e = dict(fase=f"{a}-{b}°", n=int(k.sum()), observada_media=round(float(obs[k].mean()), 2), modelo_media=round(float(mod[k].mean()), 2),
                     vies=round(float((mod[k] - obs[k]).mean()), 2), desvio=round(float((mod[k] - obs[k]).std()), 2))
            res["residuo_por_fase"].append(e)
            print("  ", e)

    # laboratory curves of the panel: equivalent diffuse reflectance away from the specular glint
    res["laboratorio"] = {}
    for nome in ("solar_array_brdf.csv", "chassis_brdf.csv"):
        a = np.loadtxt(DADOS / nome, comments="#")
        linhas = []
        for inc in np.unique(a[:, 0]):
            s = a[a[:, 0] == inc]
            k = int(np.argmax(s[:, 4]))
            longe = s[np.abs(s[:, 2] - s[k, 2]) > 25][:, 4]
            linhas.append(dict(incidencia_graus=float(inc), pico_sr=float(s[k, 4]), mediana_longe_do_pico_sr=round(float(np.median(longe)), 5),
                               albedo_difuso_equivalente=round(float(np.pi * np.median(longe)), 4)))
        res["laboratorio"][nome] = linhas
        print(nome, [(l["incidencia_graus"], l["albedo_difuso_equivalente"]) for l in linhas])

    (AQUI.parent / "results").mkdir(exist_ok=True)
    (AQUI.parent / "results" / "starlink_validation.json").write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    print("gravado:", AQUI.parent / "results" / "starlink_validation.json")


if __name__ == "__main__":
    main()
