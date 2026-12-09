"""Constellation scenarios (Sections 2.1 and 4.1): the three readings of the local time of the planes of shells 2, 4 and 6,
with shell 4 drifting (97.2°, as in the order) or sun-synchronous, and the equal split of earlier versions.

The SpaceX letter to the FCC of 29 May 2026 gives two planes per subshell in these shells, but neither the local time nor the
node tolerance. The three scenarios cover the possible readings:
  nodes within ±10° (reference): two planes per subshell, at 06:00 and at 18:00, with the nodes spread within ±10°;
  exact nodes:                   the same planes, exactly at 06:00 and at 18:00;
  all at 18:00:                  one plane per satellite, at 18:00 with a Gaussian spread of 45 min.
"""
from common import rodar, gravar, cenas, ler_html
from variants import planos, camada4_heliossincrona, divisao_igual, dispersao_p10, planos_dd, por_camada, por_magnitude, sorteio_dos_planos

base = ler_html()
CENAS = ("2035", "2038", "2040", "2040, amanhecer")
CASOS = [
    ("dois planos por subcamada, nós em ±10° (referência)", None),
    ("dois planos por subcamada, nós exatos", planos(base, "ex")),
    ("todos os planos às 18:00 ± 45 min", planos(base, "dd")),
    ("nós em ±10°, camada 4 heliossíncrona", camada4_heliossincrona(base)),
    ("nós exatos, camada 4 heliossíncrona", camada4_heliossincrona(planos(base, "ex"))),
    ("todos às 18:00 ± 45 min, camada 4 heliossíncrona", camada4_heliossincrona(planos(base, "dd"))),
    ("nós em ±10°, 1/6 dos satélites por camada", divisao_igual(base)),
    ("todos às 18:00 ± 45 min, 1/6 por camada (versões anteriores)", divisao_igual(planos(base, "dd"))),
]
res = {"cenas": [], "noite_de_2040": []}
ref = None
print(f"{'cenário':62s} " + "  ".join(f"{c:>16s}" for c in CENAS))
for nome, html in CASOS:
    c = cenas(rodar("count.js", html=html))
    v = [c[k]["visiveis"] for k in CENAS]
    ref = ref or v
    res["cenas"].append(dict(caso=nome, visiveis=dict(zip(CENAS, v)), acima={k: c[k]["acima"] for k in CENAS}, iluminados={k: c[k]["iluminados"] for k in CENAS},
                             diferenca_pct=dict(zip(CENAS, [round(100 * (a / b - 1), 1) for a, b in zip(v, ref)]))))
    print(f"{nome:62s} " + "  ".join(f"{a:>7} ({100 * (a / b - 1):+5.1f}%)" for a, b in zip(v, ref)), flush=True)

print()
print(f"{'noite de 2040':62s}  máximo ao anoitecer (min após o pôr, Sol)   máximo ao amanhecer (min antes do nascer, Sol)   primeiro e último visíveis   horas sem nenhum")
for nome, html in CASOS[:3]:
    n = rodar("night.js", html=html)
    meio = (n["sunset"] + n["sunrise"]) / 2
    a = max((r for r in n["rows"] if r["t"] < meio), key=lambda r: r["naked"])
    m = max((r for r in n["rows"] if r["t"] >= meio), key=lambda r: r["naked"])
    vis = [r for r in n["rows"] if r["naked"] > 0]
    tarde = [r for r in vis if r["t"] < meio]; manha = [r for r in vis if r["t"] >= meio]
    dur_a = (tarde[-1]["t"] - tarde[0]["t"]) / 3600e3; dur_m = (manha[-1]["t"] - manha[0]["t"]) / 3600e3
    sem = (manha[0]["t"] - tarde[-1]["t"]) / 3600e3
    res["noite_de_2040"].append(dict(caso=nome, anoitecer=a["naked"], min_apos_o_por=round((a["t"] - n["sunset"]) / 60e3), sol_anoitecer=a["el"],
                                     amanhecer=m["naked"], min_antes_do_nascer=round((n["sunrise"] - m["t"]) / 60e3), sol_amanhecer=m["el"],
                                     horas_visiveis_anoitecer=round(dur_a, 2), horas_visiveis_amanhecer=round(dur_m, 2), horas_sem_nenhum=round(sem, 2),
                                     serie=[[round((r["t"] - n["sunset"]) / 60e3), r["el"], r["naked"]] for r in n["rows"]]))
    print(f"{nome:62s}  {a['naked']:>6} ({(a['t'] - n['sunset']) / 60e3:>3.0f} min, {a['el']:>6.1f}°)              {m['naked']:>6} ({(n['sunrise'] - m['t']) / 60e3:>3.0f} min, {m['el']:>6.1f}°)"
          f"                 {dur_a:4.2f} h e {dur_m:4.2f} h          {sem:4.2f} h", flush=True)

# Node spread: the constellation assumption that weighs most. Two planes per subshell with nodes within ±g degrees,
# and all planes at 18:00 with a Gaussian spread of s minutes.
res["dispersao_dos_nos"] = []
print()
print("dispersão dos nós                                  2035     2038     2040   2040, amanhecer")
for nome, html in ([(f"dois planos, nós em ±{g}°".replace(".", ","), None if g == 10 else dispersao_p10(base, g)) for g in (0, 2.5, 5, 10, 15, 20)]
                   + [(f"todos às 18:00, desvio padrão de {s} min", planos_dd(base, 18, s)) for s in (15, 30, 45, 60)]):
    c = cenas(rodar("count.js", html=html))
    v = [c[k]["visiveis"] for k in CENAS]
    res["dispersao_dos_nos"].append(dict(caso=nome, visiveis=dict(zip(CENAS, v))))
    print(f"{nome:46s} " + "  ".join(f"{x:>7}" for x in v), flush=True)

# Where the visible satellites come from in each scenario: count per shell in 2040.
res["por_camada"] = []
print()
print("visíveis por camada, 2040: camadas de 30°, camada 2, camada 4, camada 6 (anoitecer | amanhecer)")
for nome, html in CASOS[:3]:
    c = cenas(rodar("count.js", html=por_camada(html or base)))
    e = {}
    for k in ("2040", "2040, amanhecer"):
        e[k] = dict(zip(("camadas de 30°", "camada 2", "camada 4", "camada 6"), (c[k]["acima"], c[k]["iluminados"], c[k]["acima30"], c[k]["visiveis"])))
    res["por_camada"].append(dict(caso=nome, **e))
    print(f"{nome:62s} " + " | ".join("  ".join(f"{x:>7}" for x in e[k].values()) for k in e), flush=True)

# Count by fixed magnitude cut in the 2040 scenes (reference), for comparison with the variable limit.
c = cenas(rodar("count.js", html=por_magnitude(base)))
res["corte_fixo_2040"] = {k: dict(zip(("V<3", "V<4", "V<5", "V<6"), (c[k]["acima"], c[k]["iluminados"], c[k]["acima30"], c[k]["visiveis"]))) for k in ("2040", "2040, amanhecer")}
print()
print("corte fixo de magnitude, referência:", res["corte_fixo_2040"])

# Other random draws of the node offset of each plane (there are 108 planes in shells 2, 4 and 6).
res["sorteios_dos_planos"] = []
print()
print("sorteio dos planos        2035     2038     2040   2040, amanhecer")
for s in (20260529, 1, 2, 3, 4, 5):
    c = cenas(rodar("count.js", html=None if s == 20260529 else sorteio_dos_planos(base, s)))
    v = [c[k]["visiveis"] for k in CENAS]
    res["sorteios_dos_planos"].append(dict(semente=s, visiveis=dict(zip(CENAS, v))))
    print(f"{s:>12}        " + "  ".join(f"{x:>7}" for x in v), flush=True)
gravar("planes.json", res, compacto=True)
