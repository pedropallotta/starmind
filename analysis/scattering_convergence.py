"""Convergence of the multiple scattering of the sky with the number of directions in the integral (Section 3.1 of the paper).

The model uses 24 × 24 = 576 directions. An earlier version, with 64, made the twilight about 1 magnitude
too dark. The script redoes the zenith at the Chapada with 8 × 8, 16 × 16, 24 × 24, 32 × 32 and 48 × 48 directions.
"""
from common import rodar, gravar, ler_html
from variants import direcoes_do_espalhamento_multiplo

base = ler_html()
res = {}
for lado in (8, 16, 24, 32, 48):
    r = rodar("sky_zenith_site.js", html=None if lado == 24 else direcoes_do_espalhamento_multiplo(base, lado))
    res[str(lado * lado)] = r
    print(f"{lado * lado:>5} direções: " + "  ".join(f"{v:>6.2f}" for _, v in r["crepusculo"]) + f"   meia-noite {r['meia_noite']:.2f}", flush=True)
ref = dict(res["2304"]["crepusculo"])
for n, r in res.items():
    r["maior_diferenca_para_2304"] = round(max(abs(v - ref[s]) for s, v in r["crepusculo"]), 3)
    print(n, "direções: maior diferença para 2.304 direções:", r["maior_diferenca_para_2304"], "mag")
gravar("scattering_convergence.json", res)
