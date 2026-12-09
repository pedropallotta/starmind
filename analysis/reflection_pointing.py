"""Two assumptions of the brightness model that the paper left untested (Section 5.2):
  - the shape of the panel reflection: curve measured in the laboratory instead of the diffuse plate with glass glint;
  - the pointing scatter: each satellite with its own error, instead of all with the same orientation.
"""
from common import rodar, gravar, cenas, ler_html, trocar
from variants import painel_laboratorio, apontamento_disperso

base = ler_html()
casos = {
    "referência": None,
    "painel com a curva medida em laboratório (5° de incidência)": painel_laboratorio(base, "tabela"),
    "painel com o ajuste binomial da curva de laboratório": painel_laboratorio(base, "ajuste"),
    "painel com a curva medida e corpo com albedo 0,05": trocar(painel_laboratorio(base, "tabela"), "RHO_BUS: 0.3,", "RHO_BUS: 0.05,"),
}
for sg in (0.5, 1, 2, 3, 5):
    casos[f"erro de apontamento com desvio padrão de {str(sg).replace('.', ',')}°"] = apontamento_disperso(base, sg)
casos["erro de apontamento com desvio padrão de 3°, só no painel (radiador alinhado)"] = apontamento_disperso(base, 3, com_radiador=False)
com_fundo = ("referência", "painel com a curva medida em laboratório (5° de incidência)", "erro de apontamento com desvio padrão de 1°", "erro de apontamento com desvio padrão de 3°")

res, ref = [], None
for nome, html in casos.items():
    c = cenas(rodar("count.js", html=html))
    v = c["2040"]["visiveis"]
    ref = ref or v
    e = {"caso": nome, "visiveis_2035": c["2035"]["visiveis"], "visiveis_2038": c["2038"]["visiveis"], "visiveis_2040": v,
         "amanhecer_2040": c["2040, amanhecer"]["visiveis"], "diferenca_pct": round(100 * (v / ref - 1), 1), "mais_brilhante_2040": c["2040"]["maisBrilhante"]}
    if nome in com_fundo:
        e["fundo_do_ceu_S10"] = rodar("sky_background.js", html=html)      # zenith, 30° east, 15° east; with and without the satellite light
    res.append(e)
    print(f"{nome:82s} 2040 {v:>6} ({100 * (v / ref - 1):+5.1f}%)  mais brilhante {c['2040']['maisBrilhante']:>6}  amanhecer {c['2040, amanhecer']['visiveis']:>6}  {e.get('fundo_do_ceu_S10', '')}", flush=True)
gravar("reflection_pointing.json", res)
