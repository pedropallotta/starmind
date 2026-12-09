"""Where the difference from Boley, Lawler and Rein (2026) comes from (Section 4.6).

They obtain 100,000 to 110,000 satellites with V < 6 (8.3% to 9.2% of 1,198,120 in orbit), at 30° N, at the December solstice,
at 18 h local solar time. The script uses the same 160 m² Lambertian sphere and brings this work's calculation closer to theirs,
one difference at a time and then all combined, at 30° S at dusk on 9 June 2040.

The differences come from their paper and code (github.com/norabolig/odc_sky_impacts): extinction of 0.15 mag per airmass;
the three sun-synchronous rings at the terminator (the 707 to 744 km shell does not drift); exact nodes or nodes within ±10°; cylindrical shadow.
The satellites per shell (maxima of the SpaceX letter) and the two planes per subshell are already those of the reference model.
"""
from common import rodar, gravar, ler_html
from variants import esfera160, por_magnitude, extincao_kasten_young, camada4_heliossincrona, planos, sombra_cilindrica

N_BOLEY = 1198120
BOLEY = {"nós em ±10°": (59000, 78000, 93000, 100000), "nós exatos": (66000, 85000, 98000, 110000)}
CORTES = ("V<3", "V<4", "V<5", "V<6")
base = ler_html()


def contar(html):
    """Fraction of the satellites in orbit with V < 3, 4, 5 and 6 at 30° S, in June, at 18:00 local solar time."""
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
gravar("boley_difference.json", res)
