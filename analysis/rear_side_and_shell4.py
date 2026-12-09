"""Two tests requested in the review of the English version (November 2026).

1. Light through the back of the panel. The count is decided by the satellites seen from behind, and in the reference model the panel
   only returns Earthshine backwards. Here the panel transmits a fraction of the sunlight (variants.painel_translucido),
   one assumption at a time and combined with the favorable level of the joint uncertainty (uncertainty.py).
2. Shell 4 (707 to 744 km, 97.2°). In the reference model each satellite drifts from its own launch. Here:
   a) the count per shell includes the 2038 dawn, to show the dependence on the epoch;
   b) the shell enters as whole planes, shifted by 0 to 11 h relative to the terminator (variants.camada4_planos_inteiros).
"""
from common import rodar, gravar, cenas, ler_html, trocar
from variants import (painel_translucido, amanhecer_de_2038, camada4_planos_inteiros, camada4_heliossincrona, por_camada,
                       planos, radiador_desalinhado)

base = ler_html()
CENAS = ("2035", "2038", "2040", "2040, amanhecer")
CENAS5 = ("2035", "2038", "2038, amanhecer", "2040", "2040, amanhecer")


def visiveis(html, consulta=""):
    c = cenas(rodar("count.js", html=html, consulta=consulta))
    return {k: c[k]["visiveis"] for k in CENAS}, {k: c[k]["maisBrilhante"] for k in CENAS}


def por_camadas(html):
    """{scene: {shells 1+3+5, shell 2, shell 4, shell 6, total}} with the 2038 dawn scene included."""
    c = cenas(rodar("count.js", html=por_camada(amanhecer_de_2038(html))))
    out = {}
    for k in CENAS5:
        r = c[k]
        out[k] = {"camadas 1, 3 e 5": r["acima"], "camada 2": r["iluminados"], "camada 4": r["acima30"], "camada 6": r["visiveis"],
                  "total": r["acima"] + r["iluminados"] + r["acima30"] + r["visiveis"]}
    return out


res = {}

# ---- 1. translucent panel, one assumption at a time ----
ref, _ = visiveis(None)
print("referência", ref, flush=True)
res["referencia"] = ref
res["painel_translucido"] = []
for tau in (0.001, 0.002, 0.005, 0.01, 0.02):
    v, b = visiveis(painel_translucido(base, tau))
    res["painel_translucido"].append(dict(transmitancia=tau, visiveis=v, mais_brilhante=b,
                                          diferenca_pct={k: round(100 * (v[k] / ref[k] - 1), 1) for k in CENAS}))
    print(f"transmitância {tau:.3f}:", v, flush=True)


# ---- 1b. favorable level of the joint uncertainty with 1% transmittance ----
def favoravel(h):
    h = radiador_desalinhado(trocar(h, "RHO_BUS: 0.3,", "RHO_BUS: 0.9,"), 5)
    return trocar(h, "float nelm = 7.93 - 5.0", "float nelm = 8.43 - 5.0")


PLANOS = [("nós exatos", lambda h: planos(h, "ex")), ("nós em ±10°", lambda h: h), ("todos às 18:00 ± 45 min", lambda h: planos(h, "dd"))]
CAMADA4 = [("camada 4 derivando", lambda h: h), ("camada 4 heliossíncrona", camada4_heliossincrona)]
res["favoravel_com_1pct"] = []
for n4, f4 in CAMADA4:
    for npl, fpl in PLANOS:
        v, _ = visiveis(painel_translucido(favoravel(fpl(f4(base))), 0.01), "?ar=limpo")
        res["favoravel_com_1pct"].append(dict(planos=npl, camada4=n4, visiveis=v))
        print(f"favorável + 1%, {npl}, {n4}:", v, flush=True)

# ---- 2a. count per shell, with the 2038 dawn ----
res["por_camada"] = {"camada 4 derivando por satélite (referência)": por_camadas(base),
                     "camada 4 heliossíncrona": por_camadas(camada4_heliossincrona(base))}
for nome, d in res["por_camada"].items():
    for k in CENAS5:
        print(f"{nome:46s} {k:18s}", d[k], flush=True)

# ---- 2b. shell 4 as whole planes, shifted relative to the terminator ----
res["camada4_planos_inteiros"] = []
for delta in range(12):
    d = por_camadas(camada4_planos_inteiros(base, delta))
    res["camada4_planos_inteiros"].append(dict(deslocamento_h=delta, cenas=d))
    print(f"planos inteiros, deslocamento de {delta:2d} h: " + "  ".join(f"{k}: camada 4 = {d[k]['camada 4']}, total = {d[k]['total']}" for k in CENAS5[1:]), flush=True)

gravar("rear_side_and_shell4.json", res)
