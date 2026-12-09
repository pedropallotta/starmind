"""Equation 6 with the Hecht (1947) sky-background constant as transcribed by Crumey (2014) (Section 5.2.4 of the paper).

Equation 6 follows Schaefer (1990, Equation 2). Crumey (2014, Equation 20) gives the same formula with the constant that
multiplies the background brightness pi times smaller, which makes the naked-eye limit 0.5 to 1.0 magnitude fainter between
22 and 18 mag/arcsec². The script redoes the scenes and the stars with this constant.
"""
import math

from common import rodar, gravar, cenas, ler_html
from variants import limite_hecht_por_crumey

CENAS = ("2035", "2038", "2040", "2040, amanhecer")
eq6 = lambda mu, e=4.316: 7.93 - 5 * math.log10(10 ** (e - mu / 5) + 1)
res = {"curvas": [dict(fundo=mu, schaefer=round(eq6(mu), 2), hecht_por_crumey=round(eq6(mu, 4.0674), 2)) for mu in (22, 21.3, 21, 20, 19, 18)]}
for c in res["curvas"]:
    print(c)
html = limite_hecht_por_crumey(ler_html())
ref, alt = cenas(rodar("count.js")), cenas(rodar("count.js", html=html))
res["cenas"] = {k: dict(schaefer=ref[k]["visiveis"], hecht_por_crumey=alt[k]["visiveis"], diferenca_pct=round(100 * (alt[k]["visiveis"] / ref[k]["visiveis"] - 1), 1)) for k in CENAS}
for k in CENAS:
    print(k, res["cenas"][k], flush=True)
res["estrelas"] = rodar("stars.js", html=html)
for e in res["estrelas"]:
    print(e)
gravar("hecht_limit.json", res)
