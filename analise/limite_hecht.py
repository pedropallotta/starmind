"""Equação 6 com a constante do fundo do céu de Hecht (1947) como Crumey (2014) a transcreve (Seção 5.2.4 do artigo).

A Equação 6 segue Schaefer (1990, Equação 2). Crumey (2014, Equação 20) dá a mesma fórmula com a constante que
multiplica o brilho do fundo pi vezes menor, o que torna o limite do olho de 0,5 a 1,0 magnitude mais fraco entre
22 e 18 mag/arcsec². O roteiro refaz as cenas e as estrelas com essa constante.
"""
import math

from comum import rodar, gravar, cenas, ler_html
from variantes import limite_hecht_por_crumey

CENAS = ("2035", "2038", "2040", "2040, amanhecer")
eq6 = lambda mu, e=4.316: 7.93 - 5 * math.log10(10 ** (e - mu / 5) + 1)
res = {"curvas": [dict(fundo=mu, schaefer=round(eq6(mu), 2), hecht_por_crumey=round(eq6(mu, 4.0674), 2)) for mu in (22, 21.3, 21, 20, 19, 18)]}
for c in res["curvas"]:
    print(c)
html = limite_hecht_por_crumey(ler_html())
ref, alt = cenas(rodar("contagem.js")), cenas(rodar("contagem.js", html=html))
res["cenas"] = {k: dict(schaefer=ref[k]["visiveis"], hecht_por_crumey=alt[k]["visiveis"], diferenca_pct=round(100 * (alt[k]["visiveis"] / ref[k]["visiveis"] - 1), 1)) for k in CENAS}
for k in CENAS:
    print(k, res["cenas"][k], flush=True)
res["estrelas"] = rodar("estrelas.js", html=html)
for e in res["estrelas"]:
    print(e)
gravar("limite_hecht.json", res)
