"""Joint uncertainty of the count (Section 5.2): combinations of the assumptions that weigh most, instead of one at a time.

Three axes, varied together:
  constellation: the three plane scenarios (exact nodes, nodes within ±10°, all at 18:00), with shell 4 drifting or sun-synchronous;
  satellite and observer, at three levels:
    unfavorable to visibility: panel with the Starlink v1.5 laboratory curve, body with albedo 0.05, radiator aligned,
        naked-eye limit 0.5 magnitude brighter and sky background 0.6 magnitude brighter below 30° elevation;
    reference;
    favorable to visibility: body with albedo 0.9, radiator 5° out of alignment, naked-eye limit 0.5 magnitude fainter and clean air.
The extreme levels combine the worst and the best cases tested one by one; they are corners, not a probability distribution.
"""
from common import rodar, gravar, cenas, ler_html, trocar
from variants import planos, camada4_heliossincrona, painel_laboratorio, fundo_mais_claro, radiador_desalinhado, corpo_cubo

base = ler_html()
CENAS = ("2035", "2038", "2040", "2040, amanhecer")


def desfavoravel(h):
    h = trocar(painel_laboratorio(h, "tabela"), "RHO_BUS: 0.3,", "RHO_BUS: 0.05,")
    return fundo_mais_claro(trocar(h, "float nelm = 7.93 - 5.0", "float nelm = 7.43 - 5.0"), 0.6)


def favoravel(h):
    h = radiador_desalinhado(trocar(h, "RHO_BUS: 0.3,", "RHO_BUS: 0.9,"), 5)
    return trocar(h, "float nelm = 7.93 - 5.0", "float nelm = 8.43 - 5.0")


NIVEIS = [("desfavorável", desfavoravel, ""), ("referência", lambda h: h, ""), ("favorável", favoravel, "?ar=limpo")]
PLANOS = [("nós exatos", lambda h: planos(h, "ex")), ("nós em ±10°", lambda h: h), ("todos às 18:00 ± 45 min", lambda h: planos(h, "dd"))]
CAMADA4 = [("camada 4 derivando", lambda h: h), ("camada 4 heliossíncrona", camada4_heliossincrona)]

res = []
print(f"{'constelação':52s} {'satélite e observador':22s} " + "  ".join(f"{c:>16s}" for c in CENAS))
for n4, f4 in CAMADA4:
    for npl, fpl in PLANOS:
        for nn, fn, consulta in NIVEIS:
            h = fn(fpl(f4(base)))
            c = cenas(rodar("count.js", html=None if h is base else h, consulta=consulta))
            v = [c[k]["visiveis"] for k in CENAS]
            res.append(dict(planos=npl, camada4=n4, nivel=nn, visiveis=dict(zip(CENAS, v))))
            print(f"{npl + ', ' + n4:52s} {nn:22s} " + "  ".join(f"{x:>16}" for x in v), flush=True)
for k in CENAS:
    vs = [r["visiveis"][k] for r in res]
    rf = [r["visiveis"][k] for r in res if r["nivel"] == "referência"]
    print(f"{k}: de {min(vs)} a {max(vs)}; só no nível de referência: de {min(rf)} a {max(rf)}")

# the body as an aligned cube, in the three plane scenarios (an observer who sees the satellite from behind no longer sees the sunlit body)
cubo = []
for npl, fpl in PLANOS:
    c = cenas(rodar("count.js", html=corpo_cubo(fpl(base))))
    v = [c[k]["visiveis"] for k in CENAS]
    cubo.append(dict(planos=npl, visiveis=dict(zip(CENAS, v))))
    print(f"corpo cúbico alinhado, {npl:30s} " + "  ".join(f"{x:>8}" for x in v), flush=True)
gravar("uncertainty.json", dict(combinacoes=res, corpo_cubico=cubo))
