"""Geographic and statistical coverage (Section 4.4): latitudes from 80° S to 80° N, including the polar circles,
other longitudes and other random draws of the constellation.

Ideal dark site in all cases (no light pollution, flat horizon, same altitude and same air as the Chapada).
The model does not include aurora, which brightens the sky at high latitudes.
"""
import json

from common import rodar, gravar, cenas, ler_html, trocar
from variants import planos_dd

LATS = [-80, -66.56, -60, -50, -30, -14.13, 0, 14.13, 30, 50, 60, 66.56, 80]
EPOCA = {"06": "junho", "10": "outubro", "01": "janeiro"}


def hs(m):
    """Minutes since solar noon -> mean solar time."""
    return "%02d:%02d" % (((m + 720) % 1440) // 60, m % 60)


def resumo(e):
    """Rows: [minute, Sun altitude, above the horizon, sunlit, sunlit above 30°, visible]."""
    rows = e["rows"]
    escuro = [r for r in rows if r[1] < -0.833]
    pico = max(rows, key=lambda r: r[5])
    meia = min(rows, key=lambda r: abs(r[0] - 720))
    return dict(latitude=e["lat"], data=e["data"], sol_min=min(r[1] for r in rows), sol_max=max(r[1] for r in rows),
                horas_de_sol_abaixo_do_horizonte=round(len(escuro) * 5 / 60, 1),
                maximo=pico[5], hora_do_maximo=hs(pico[0]), sol_no_maximo=pico[1],
                horas_com_satelites=round(sum(1 for r in rows if r[5] > 0) * 5 / 60, 1),
                horas_com_mais_de_mil=round(sum(1 for r in rows if r[5] > 1000) * 5 / 60, 1),
                horas_com_mais_de_10_mil=round(sum(1 for r in rows if r[5] > 10000) * 5 / 60, 1),
                horas_escuras_sem_nenhum=round(sum(1 for r in escuro if r[5] == 0) * 5 / 60, 1),
                meia_noite=meia[5], sol_a_meia_noite=meia[1])


res = {}

# 1. latitudes
g = rodar("grid.js", prefixo=f"window.__LATS = {json.dumps(LATS)}; window.__SEM_ESTRELAS = true;\n", limite=1800)
res["latitudes"] = [resumo(e) for e in g["out"]]
res["series"] = [dict(latitude=e["lat"], data=e["data"], colunas=["minuto desde o meio-dia solar", "altura do Sol (°)", "visíveis a olho nu"],
                      linhas=[[r[0], r[1], r[5]] for r in e["rows"][::2]]) for e in g["out"]]      # every 10 minutes
print("latitude  época     Sol (mín a máx)   máximo (hora, Sol)        horas: com satélites | >1.000 | >10.000 | escuras sem nenhum   meia-noite")
for r in sorted(res["latitudes"], key=lambda r: (r["data"], -r["latitude"])):
    print(f"{r['latitude']:>7}  {EPOCA[r['data'][5:7]]:8s} {r['sol_min']:>6.1f} a {r['sol_max']:>5.1f}   {r['maximo']:>6} ({r['hora_do_maximo']}, {r['sol_no_maximo']:>6.1f}°)"
          f"          {r['horas_com_satelites']:>5.1f} | {r['horas_com_mais_de_mil']:>5.1f} | {r['horas_com_mais_de_10_mil']:>5.1f} | {r['horas_escuras_sem_nenhum']:>5.1f}             {r['meia_noite']:>6}", flush=True)

# 2. longitudes: same latitude and same June night, at four longitudes
res["longitudes"] = []
print("\nlongitude  latitude  máximo ao anoitecer  máximo ao amanhecer")
for lon in (-47.51, 30.0, 120.0, -120.0):
    g = rodar("grid.js", prefixo=f"window.__LATS = [-14.13, 50]; window.__LON = {lon}; window.__EPOCAS = [0]; window.__SEM_ESTRELAS = true;\n")
    for e in g["out"]:
        a = max((r for r in e["rows"] if r[0] < 720), key=lambda r: r[5])
        m = max((r for r in e["rows"] if r[0] >= 720), key=lambda r: r[5])
        res["longitudes"].append(dict(longitude=lon, latitude=e["lat"], data=e["data"], anoitecer=a[5], amanhecer=m[5]))
        print(f"{lon:>9}  {e['lat']:>7}  {a[5]:>8} ({hs(a[0])})     {m[5]:>8} ({hs(m[0])})", flush=True)

# 3. other random draws of the constellation: the seed changes the altitude, plane, position and launch date of each satellite
res["sorteios"] = []
print("\nsemente       2035    2038    2040   2040 amanhecer")
for semente in (20261125, 1, 2, 3, 4, 5):
    html = None if semente == 20261125 else trocar(ler_html(), "const R = rng(20261125);", f"const R = rng({semente});")
    c = cenas(rodar("count.js", html=html))
    res["sorteios"].append(dict(semente=semente, visiveis_2035=c["2035"]["visiveis"], visiveis_2038=c["2038"]["visiveis"],
                                visiveis_2040=c["2040"]["visiveis"], amanhecer_2040=c["2040, amanhecer"]["visiveis"]))
    print(f"{semente:>9}  {c['2035']['visiveis']:>6}  {c['2038']['visiveis']:>6}  {c['2040']['visiveis']:>6}  {c['2040, amanhecer']['visiveis']:>6}", flush=True)

# 4. asymmetry between the hemispheres at high latitudes: the same calculation with the ascending node at 06:00
res["no_ascendente"] = []
pre = "window.__LATS = [80, 66.56, -66.56, -80]; window.__EPOCAS = [0, 2]; window.__SEM_ESTRELAS = true;" + chr(10)
print()
print("nó ascendente   latitude  data        máximo  horas com satélites")
for nome, html in (("06:00 e 18:00, nós em ±10° (referência)", None), ("todos às 18:00 ± 45 min", planos_dd(ler_html(), 18)), ("todos às 06:00 ± 45 min", planos_dd(ler_html(), 6))):
    for e in rodar("grid.js", html=html, prefixo=pre)["out"]:
        r = resumo(e)
        res["no_ascendente"].append(dict(no_ascendente=nome, latitude=r["latitude"], data=r["data"], maximo=r["maximo"], horas_com_satelites=r["horas_com_satelites"]))
        print(f"{nome:>40}  {r['latitude']:>8}  {r['data']}  {r['maximo']:>6}  {r['horas_com_satelites']:>5.1f}", flush=True)
gravar("coverage.json", res, compacto=True)
