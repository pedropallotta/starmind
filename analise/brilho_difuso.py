"""Brilho difuso do céu: a grandeza deste artigo contra a de Jangid et al. (2026) (Seção 5.1).

O artigo mede a luz dos satélites espalhada pela atmosfera, que entra no fundo do céu visto pelo olho.
Jangid et al. somam a luz direta de todos os satélites iluminados acima do horizonte e a repartem pelo céu.
O roteiro calcula as duas, ao longo do anoitecer de 2040 na Chapada, para o AI1 e para a esfera de 160 m².
"""
from comum import rodar, gravar, ler_html
from comum import trocar
from variantes import esfera160, painel_fora20, radiador_desalinhado

res = {}
base = ler_html()
# satélite aproximado ao de Jangid et al. (2026): painel de 400 kW (o dobro da área), 20° fora do Sol, e radiador com 5° de desalinhamento
jangid = painel_fora20(radiador_desalinhado(trocar(base, "A_ARR: 840.0,", "A_ARR: 1680.0,"), 5))
for nome, html in (("AI1 (modelo de referência)", None), ("esfera lambertiana de 160 m²", esfera160(base)),
                   ("painel de 1.680 m² a 20° do Sol e radiador 5° desalinhado", jangid)):
    r = rodar("luz_direta_noite.js", html=html)
    res[nome] = r
    print()
    print(nome)
    print("min após o pôr  Sol     zênite sem / com satélites (S10)  espalhada   luz direta repartida no céu (S10)   direta/natural   iluminados  visíveis")
    for l in r:
        c = l["cortes"][0]
        esp = 100 * (l["zenite_com"] / l["zenite_sem"] - 1)
        print(f"{l['min']:>8}     {l['sol']:>6.1f}°      {l['zenite_sem']:>6} / {l['zenite_com']:<6}            {esp:>+6.0f}%        {c['direta_S10']:>8}                     {100 * c['direta_S10'] / c['natural_sem_S10']:>+7.0f}%      {c['iluminados']:>8}  {c['visiveis']:>8}", flush=True)
gravar("brilho_difuso.json", res)
