"""Dois testes pedidos na revisão da versão em inglês (novembro de 2026).

1. Luz pelo verso do painel. A contagem é decidida pelos satélites vistos por trás, e no modelo de referência o painel
   só devolve para trás a luz da Terra. Aqui o painel deixa passar uma fração da luz do Sol (variantes.painel_translucido),
   uma premissa por vez e somada ao nível favorável da incerteza conjunta (incerteza.py).
2. Camada 4 (707 a 744 km, 97,2°). No modelo de referência cada satélite deriva desde o próprio lançamento. Aqui:
   a) a contagem por camada inclui o amanhecer de 2038, para mostrar a dependência da época;
   b) a camada entra em planos inteiros, deslocados de 0 a 11 h em relação ao terminador (variantes.camada4_planos_inteiros).
"""
from comum import rodar, gravar, cenas, ler_html, trocar
from variantes import (painel_translucido, amanhecer_de_2038, camada4_planos_inteiros, camada4_heliossincrona, por_camada,
                       planos, radiador_desalinhado)

base = ler_html()
CENAS = ("2035", "2038", "2040", "2040, amanhecer")
CENAS5 = ("2035", "2038", "2038, amanhecer", "2040", "2040, amanhecer")


def visiveis(html, consulta=""):
    c = cenas(rodar("contagem.js", html=html, consulta=consulta))
    return {k: c[k]["visiveis"] for k in CENAS}, {k: c[k]["maisBrilhante"] for k in CENAS}


def por_camadas(html):
    """{cena: {camadas 1+3+5, camada 2, camada 4, camada 6, total}} com a cena de 2038 ao amanhecer incluída."""
    c = cenas(rodar("contagem.js", html=por_camada(amanhecer_de_2038(html))))
    out = {}
    for k in CENAS5:
        r = c[k]
        out[k] = {"camadas 1, 3 e 5": r["acima"], "camada 2": r["iluminados"], "camada 4": r["acima30"], "camada 6": r["visiveis"],
                  "total": r["acima"] + r["iluminados"] + r["acima30"] + r["visiveis"]}
    return out


res = {}

# ---- 1. painel translúcido, uma premissa por vez ----
ref, _ = visiveis(None)
print("referência", ref, flush=True)
res["referencia"] = ref
res["painel_translucido"] = []
for tau in (0.001, 0.002, 0.005, 0.01, 0.02):
    v, b = visiveis(painel_translucido(base, tau))
    res["painel_translucido"].append(dict(transmitancia=tau, visiveis=v, mais_brilhante=b,
                                          diferenca_pct={k: round(100 * (v[k] / ref[k] - 1), 1) for k in CENAS}))
    print(f"transmitância {tau:.3f}:", v, flush=True)


# ---- 1b. nível favorável da incerteza conjunta com 1% de transmitância ----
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

# ---- 2a. contagem por camada, com o amanhecer de 2038 ----
res["por_camada"] = {"camada 4 derivando por satélite (referência)": por_camadas(base),
                     "camada 4 heliossíncrona": por_camadas(camada4_heliossincrona(base))}
for nome, d in res["por_camada"].items():
    for k in CENAS5:
        print(f"{nome:46s} {k:18s}", d[k], flush=True)

# ---- 2b. camada 4 em planos inteiros, deslocados em relação ao terminador ----
res["camada4_planos_inteiros"] = []
for delta in range(12):
    d = por_camadas(camada4_planos_inteiros(base, delta))
    res["camada4_planos_inteiros"].append(dict(deslocamento_h=delta, cenas=d))
    print(f"planos inteiros, deslocamento de {delta:2d} h: " + "  ".join(f"{k}: camada 4 = {d[k]['camada 4']}, total = {d[k]['total']}" for k in CENAS5[1:]), flush=True)

gravar("verso_e_camada4.json", res)
