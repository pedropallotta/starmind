"""Alternative brightness scenarios and comparison with Boley, Lawler and Rein (2026) (Table 8 and Section 5.2):
reference model, 160 m² Lambertian sphere and panel 20° off the Sun."""
from common import rodar, gravar, cenas, ler_html
from variants import esfera160, painel_fora20, por_magnitude

base = ler_html()
res = {}
for nome, html in (("referencia", base), ("esfera160", esfera160(base)), ("painel_fora20", painel_fora20(base))):
    v = None if html is base else html
    res[nome] = r = {
        "cenas": cenas(rodar("count.js", html=v)),
        "fundo_do_ceu_S10": rodar("sky_background.js", html=v),
        # per instant: [Sun, above, sunlit, > 30°, visible by the criterion, brightest, zenith background]
        "boley_30S_junho": rodar("boley.js", html=v),
        # per instant: [Sun, m<3, m<4, m<5, m<6, ...]
        "boley_30S_junho_por_magnitude": rodar("boley.js", html=por_magnitude(html)),
    }
    print("=====", nome)
    print("  2040:", r["cenas"]["2040"], "| amanhecer:", r["cenas"]["2040, amanhecer"]["visiveis"])
    print("  fundo (zênite, 30° L, 15° L):", r["fundo_do_ceu_S10"])
    print("  30° S, junho, 18:00 [Sol, acima, ilum, >30°, critério, melhor, fundo]:", r["boley_30S_junho"]["360"])
    print("  30° S, junho, 18:00 [Sol, m<3, m<4, m<5, m<6]:", r["boley_30S_junho_por_magnitude"]["360"][:5])
gravar("scenarios.json", res)
