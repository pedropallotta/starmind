"""Cenários alternativos de brilho e comparação com Boley, Lawler e Rein (2026) (Tabela 8 e Seção 5.2):
modelo de referência, esfera lambertiana de 160 m² e painel 20° fora do Sol."""
from comum import rodar, gravar, cenas, ler_html
from variantes import esfera160, painel_fora20, por_magnitude

base = ler_html()
res = {}
for nome, html in (("referencia", base), ("esfera160", esfera160(base)), ("painel_fora20", painel_fora20(base))):
    v = None if html is base else html
    res[nome] = r = {
        "cenas": cenas(rodar("contagem.js", html=v)),
        "fundo_do_ceu_S10": rodar("fundo_ceu.js", html=v),
        # por instante: [Sol, acima, iluminados, > 30°, visíveis pelo critério, mais brilhante, fundo no zênite]
        "boley_30S_junho": rodar("boley.js", html=v),
        # por instante: [Sol, m<3, m<4, m<5, m<6, ...]
        "boley_30S_junho_por_magnitude": rodar("boley.js", html=por_magnitude(html)),
    }
    print("=====", nome)
    print("  2040:", r["cenas"]["2040"], "| amanhecer:", r["cenas"]["2040, amanhecer"]["visiveis"])
    print("  fundo (zênite, 30° L, 15° L):", r["fundo_do_ceu_S10"])
    print("  30° S, junho, 18:00 [Sol, acima, ilum, >30°, critério, melhor, fundo]:", r["boley_30S_junho"]["360"])
    print("  30° S, junho, 18:00 [Sol, m<3, m<4, m<5, m<6]:", r["boley_30S_junho_por_magnitude"]["360"][:5])
gravar("cenarios.json", res)
