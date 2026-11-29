"""Sensibilidade da contagem de 2040 ao anoitecer à mudança de uma premissa por vez (Tabela 9)."""
from comum import rodar, gravar, cenas, ler_html
from variantes import sensibilidade

ref = cenas(rodar("contagem.js"))["2040"]["visiveis"]
print(f"{'referência':72s} {ref:>6}")
res = {"referencia": ref, "variantes": []}
for nome, (html, consulta) in sensibilidade(ler_html()).items():
    c = cenas(rodar("contagem.js", html=html, consulta=consulta))
    v = c["2040"]["visiveis"]
    res["variantes"].append({"premissa": nome, "visiveis_2040": v, "diferenca_pct": round(100 * (v / ref - 1), 1),
                             "visiveis_2035": c["2035"]["visiveis"], "visiveis_2038": c["2038"]["visiveis"],
                             "amanhecer_2040": c["2040, amanhecer"]["visiveis"], "mais_brilhante_2040": c["2040"]["maisBrilhante"]})
    print(f"{nome:72s} {v:>6} {100 * (v / ref - 1):+6.1f}%")
res["variantes"].sort(key=lambda x: -x["visiveis_2040"])
gravar("sensibilidade.json", res)
