"""De onde vem a diferença para Boley, Lawler e Rein (2026) (Seção 4.6).

Eles obtêm de 100 a 110 mil satélites com V < 6 (8,3% a 9,2% de 1.198.120 em órbita), a 30° N, no solstício de dezembro,
às 18 h de hora solar. O roteiro usa a mesma esfera lambertiana de 160 m² e aproxima o cálculo deste trabalho do deles,
uma diferença por vez e depois todas somadas, a 30° S ao anoitecer de 9 de junho de 2040.

As diferenças vêm do artigo e do código deles (github.com/norabolig/odc_sky_impacts): extinção de 0,15 mag por massa de ar;
os três anéis heliossíncronos no terminador (a camada de 707 a 744 km não deriva); nós exatos ou em ±10°; sombra cilíndrica.
Os satélites por camada (máximos da carta da SpaceX) e os dois planos por subcamada já são os do modelo de referência.
"""
from comum import rodar, gravar, ler_html
from variantes import esfera160, por_magnitude, extincao_kasten_young, camada4_heliossincrona, planos, sombra_cilindrica

N_BOLEY = 1198120
BOLEY = {"nós em ±10°": (59000, 78000, 93000, 100000), "nós exatos": (66000, 85000, 98000, 110000)}
CORTES = ("V<3", "V<4", "V<5", "V<6")
base = ler_html()


def contar(html):
    """Fração dos satélites em órbita com V < 3, 4, 5 e 6 a 30° S, em junho, às 18:00 de hora solar."""
    r = rodar("boley.js", html=por_magnitude(html))["360"]
    return [x / 1e6 for x in r[1:5]]


res = {"n_boley": N_BOLEY, "boley": {k: [x / N_BOLEY for x in v] for k, v in BOLEY.items()}, "uma_por_vez": [], "acumulado": []}


def linha(nome, f):
    print(f"{nome:74s} " + "  ".join(f"{100 * x:5.2f}%" for x in f), flush=True)
    return dict(caso=nome, fracao=dict(zip(CORTES, [round(x, 5) for x in f])))


print("fração dos satélites em órbita com V < 3, 4, 5 e 6")
for k, v in BOLEY.items():
    print(f"{'Boley, Lawler e Rein (2026), ' + k:74s} " + "  ".join(f"{100 * x / N_BOLEY:5.2f}%" for x in v))
res["modelo_do_ai1"] = linha("modelo do AI1, constelação de referência", contar(base))
esf = esfera160(base)
res["esfera"] = linha("esfera de 160 m², constelação de referência (nós em ±10°)", contar(esf))

print()
print("uma diferença por vez, a partir da esfera:")
passos = [("extinção de 0,15 mag por massa de ar", lambda h: extincao_kasten_young(h, 0.15)),
          ("camada 4 heliossíncrona", camada4_heliossincrona),
          ("nós exatos", lambda h: planos(h, "ex")),
          ("todos os planos às 18:00 ± 45 min", lambda h: planos(h, "dd")),
          ("sombra cilíndrica", sombra_cilindrica)]
for nome, f in passos:
    res["uma_por_vez"].append(linha(nome, contar(f(esf))))

print()
print("diferenças acumuladas:")
h = extincao_kasten_young(esf, 0.15)
res["acumulado"].append(linha("+ extinção de 0,15 mag por massa de ar", contar(h)))
h = camada4_heliossincrona(h)
res["acumulado"].append(linha("+ camada 4 heliossíncrona   (comparar com Boley, nós em ±10°)", contar(h)))
res["acumulado"].append(linha("+ sombra cilíndrica", contar(sombra_cilindrica(h))))
hx = planos(h, "ex")
res["acumulado"].append(linha("+ nós exatos                (comparar com Boley, nós exatos)", contar(hx)))
res["acumulado"].append(linha("+ nós exatos + sombra cilíndrica", contar(sombra_cilindrica(hx))))
gravar("diferenca_boley.json", res)
