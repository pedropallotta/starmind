"""Cenários de constelação (Seções 2.1 e 4.1): as três leituras do horário local dos planos das camadas 2, 4 e 6,
com a camada 4 derivando (97,2°, como na ordem) ou heliossíncrona, e a divisão igual das versões anteriores.

A carta da SpaceX à FCC de 29/05/2026 dá dois planos por subcamada nessas camadas, mas não o horário local nem a
tolerância do nó. Os três cenários cobrem as leituras possíveis:
  nós em ±10° (referência): dois planos por subcamada, às 06:00 e às 18:00, com os nós espalhados em ±10°;
  nós exatos:               os mesmos planos, exatamente às 06:00 e às 18:00;
  todos às 18:00:           um plano por satélite, às 18:00 com dispersão gaussiana de 45 min.
"""
from comum import rodar, gravar, cenas, ler_html
from variantes import planos, camada4_heliossincrona, divisao_igual, dispersao_p10, planos_dd, por_camada, por_magnitude, sorteio_dos_planos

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
    c = cenas(rodar("contagem.js", html=html))
    v = [c[k]["visiveis"] for k in CENAS]
    ref = ref or v
    res["cenas"].append(dict(caso=nome, visiveis=dict(zip(CENAS, v)), acima={k: c[k]["acima"] for k in CENAS}, iluminados={k: c[k]["iluminados"] for k in CENAS},
                             diferenca_pct=dict(zip(CENAS, [round(100 * (a / b - 1), 1) for a, b in zip(v, ref)]))))
    print(f"{nome:62s} " + "  ".join(f"{a:>7} ({100 * (a / b - 1):+5.1f}%)" for a, b in zip(v, ref)), flush=True)

print()
print(f"{'noite de 2040':62s}  máximo ao anoitecer (min após o pôr, Sol)   máximo ao amanhecer (min antes do nascer, Sol)   primeiro e último visíveis   horas sem nenhum")
for nome, html in CASOS[:3]:
    n = rodar("noite.js", html=html)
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

# Dispersão dos nós: a premissa de constelação que mais pesa. Dois planos por subcamada com nós em ±g graus,
# e todos os planos às 18:00 com dispersão gaussiana de s minutos.
res["dispersao_dos_nos"] = []
print()
print("dispersão dos nós                                  2035     2038     2040   2040, amanhecer")
for nome, html in ([(f"dois planos, nós em ±{g}°".replace(".", ","), None if g == 10 else dispersao_p10(base, g)) for g in (0, 2.5, 5, 10, 15, 20)]
                   + [(f"todos às 18:00, desvio padrão de {s} min", planos_dd(base, 18, s)) for s in (15, 30, 45, 60)]):
    c = cenas(rodar("contagem.js", html=html))
    v = [c[k]["visiveis"] for k in CENAS]
    res["dispersao_dos_nos"].append(dict(caso=nome, visiveis=dict(zip(CENAS, v))))
    print(f"{nome:46s} " + "  ".join(f"{x:>7}" for x in v), flush=True)

# De onde vêm os satélites visíveis em cada cenário: contagem por camada em 2040.
res["por_camada"] = []
print()
print("visíveis por camada, 2040: camadas de 30°, camada 2, camada 4, camada 6 (anoitecer | amanhecer)")
for nome, html in CASOS[:3]:
    c = cenas(rodar("contagem.js", html=por_camada(html or base)))
    e = {}
    for k in ("2040", "2040, amanhecer"):
        e[k] = dict(zip(("camadas de 30°", "camada 2", "camada 4", "camada 6"), (c[k]["acima"], c[k]["iluminados"], c[k]["acima30"], c[k]["visiveis"])))
    res["por_camada"].append(dict(caso=nome, **e))
    print(f"{nome:62s} " + " | ".join("  ".join(f"{x:>7}" for x in e[k].values()) for k in e), flush=True)

# Contagem por corte fixo de magnitude nas cenas de 2040 (referência), para comparar com o limite variável.
c = cenas(rodar("contagem.js", html=por_magnitude(base)))
res["corte_fixo_2040"] = {k: dict(zip(("V<3", "V<4", "V<5", "V<6"), (c[k]["acima"], c[k]["iluminados"], c[k]["acima30"], c[k]["visiveis"]))) for k in ("2040", "2040, amanhecer")}
print()
print("corte fixo de magnitude, referência:", res["corte_fixo_2040"])

# Outros sorteios do desvio do nó de cada plano (são 108 planos nas camadas 2, 4 e 6).
res["sorteios_dos_planos"] = []
print()
print("sorteio dos planos        2035     2038     2040   2040, amanhecer")
for s in (20260529, 1, 2, 3, 4, 5):
    c = cenas(rodar("contagem.js", html=None if s == 20260529 else sorteio_dos_planos(base, s)))
    v = [c[k]["visiveis"] for k in CENAS]
    res["sorteios_dos_planos"].append(dict(semente=s, visiveis=dict(zip(CENAS, v))))
    print(f"{s:>12}        " + "  ".join(f"{x:>7}" for x in v), flush=True)
gravar("planos.json", res, compacto=True)
