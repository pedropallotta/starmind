"""Incerteza conjunta da contagem (Seção 5.2): combinações das premissas que mais pesam, em vez de uma por vez.

Três eixos, variados juntos:
  constelação: os três cenários de planos (nós exatos, nós em ±10°, todos às 18:00), com a camada 4 derivando ou heliossíncrona;
  satélite e observador, em três níveis:
    desfavorável à visibilidade: painel com a curva de laboratório do Starlink v1.5, corpo com albedo 0,05, radiador alinhado,
        limite do olho 0,5 magnitude mais brilhante e fundo do céu 0,6 magnitude mais claro abaixo de 30° de elevação;
    referência;
    favorável à visibilidade: corpo com albedo 0,9, radiador 5° fora do alinhamento, limite do olho 0,5 magnitude mais fraco e ar limpo.
Os níveis extremos reúnem os piores e os melhores casos testados um a um; são cantos, não uma distribuição de probabilidade.
"""
from comum import rodar, gravar, cenas, ler_html, trocar
from variantes import planos, camada4_heliossincrona, painel_laboratorio, fundo_mais_claro, radiador_desalinhado, corpo_cubo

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
            c = cenas(rodar("contagem.js", html=None if h is base else h, consulta=consulta))
            v = [c[k]["visiveis"] for k in CENAS]
            res.append(dict(planos=npl, camada4=n4, nivel=nn, visiveis=dict(zip(CENAS, v))))
            print(f"{npl + ', ' + n4:52s} {nn:22s} " + "  ".join(f"{x:>16}" for x in v), flush=True)
for k in CENAS:
    vs = [r["visiveis"][k] for r in res]
    rf = [r["visiveis"][k] for r in res if r["nivel"] == "referência"]
    print(f"{k}: de {min(vs)} a {max(vs)}; só no nível de referência: de {min(rf)} a {max(rf)}")

# o corpo como cubo alinhado, nos três cenários de planos (quem vê o satélite por trás deixa de ver o corpo iluminado pelo Sol)
cubo = []
for npl, fpl in PLANOS:
    c = cenas(rodar("contagem.js", html=corpo_cubo(fpl(base))))
    v = [c[k]["visiveis"] for k in CENAS]
    cubo.append(dict(planos=npl, visiveis=dict(zip(CENAS, v))))
    print(f"corpo cúbico alinhado, {npl:30s} " + "  ".join(f"{x:>8}" for x in v), flush=True)
gravar("incerteza.json", dict(combinacoes=res, corpo_cubico=cubo))
