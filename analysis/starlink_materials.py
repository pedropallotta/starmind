"""What the validation with Starlink v1.5 (starlink/validation.py) implies for the AI1 count (Section 3.2 and two rows of Table 9).

The observed Starlink v1.5 has deliberately darkened surfaces (reflective film on the chassis, panel with a
pigmented back side). Three variants of the 2040 scene:
  - diffuse albedos that the Starmind reflection law needs to reproduce the observations (panel 0.0137; body 0.178);
  - equivalent diffuse albedos of the laboratory curves, away from the specular glint (panel 0.009; body 0.05);
  - all satellites 0.65 magnitude fainter, the mean error of the unfitted model against the observations.
"""
from common import rodar, gravar, cenas, ler_html, trocar

base = ler_html()


def albedos(painel, corpo):
    return trocar(trocar(base, "RHO_ARR: 0.05,", f"RHO_ARR: {painel},"), "RHO_BUS: 0.3,", f"RHO_BUS: {corpo},")


variantes = {
    "referência (painel 0,05; corpo 0,3)": None,
    "albedos ajustados às observações do Starlink v1.5 (painel 0,0137; corpo 0,178)": albedos(0.0137, 0.178),
    "albedos das curvas de laboratório do Starlink v1.5 (painel 0,009; corpo 0,05)": albedos(0.009, 0.05),
    "todos os satélites 0,65 magnitude mais fracos": trocar(base, "float nelm = 7.93 - 5.0", "float nelm = 7.28 - 5.0"),
}
res = []
ref = None
for nome, html in variantes.items():
    c = cenas(rodar("count.js", html=html))
    v = c["2040"]["visiveis"]
    ref = ref or v
    res.append({"variante": nome, "visiveis_2035": c["2035"]["visiveis"], "visiveis_2038": c["2038"]["visiveis"], "visiveis_2040": v,
                "amanhecer_2040": c["2040, amanhecer"]["visiveis"], "diferenca_pct": round(100 * (v / ref - 1), 1), "mais_brilhante_2040": c["2040"]["maisBrilhante"]})
    print(f"{nome:82s} 2035 {c['2035']['visiveis']:>5}  2038 {c['2038']['visiveis']:>6}  2040 {v:>6} ({100 * (v / ref - 1):+5.1f}%)")
gravar("starlink_materials.json", res)
