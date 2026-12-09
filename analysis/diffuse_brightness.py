"""Diffuse sky brightness: the quantity of this paper versus that of Jangid et al. (2026) (Section 5.1).

The paper measures the satellite light scattered by the atmosphere, which enters the sky background seen by the eye.
Jangid et al. sum the direct light of all sunlit satellites above the horizon and spread it over the sky.
The script computes both, over the 2040 dusk at the Chapada, for the AI1 and for the 160 m² sphere.
"""
from common import rodar, gravar, ler_html
from common import trocar
from variants import esfera160, painel_fora20, radiador_desalinhado

res = {}
base = ler_html()
# satellite approximating that of Jangid et al. (2026): 400 kW panel (twice the area), 20° off the Sun, and radiator misaligned by 5°
jangid = painel_fora20(radiador_desalinhado(trocar(base, "A_ARR: 840.0,", "A_ARR: 1680.0,"), 5))
for nome, html in (("AI1 (modelo de referência)", None), ("esfera lambertiana de 160 m²", esfera160(base)),
                   ("painel de 1.680 m² a 20° do Sol e radiador 5° desalinhado", jangid)):
    r = rodar("direct_light_night.js", html=html)
    res[nome] = r
    print()
    print(nome)
    print("min após o pôr  Sol     zênite sem / com satélites (S10)  espalhada   luz direta repartida no céu (S10)   direta/natural   iluminados  visíveis")
    for l in r:
        c = l["cortes"][0]
        esp = 100 * (l["zenite_com"] / l["zenite_sem"] - 1)
        print(f"{l['min']:>8}     {l['sol']:>6.1f}°      {l['zenite_sem']:>6} / {l['zenite_com']:<6}            {esp:>+6.0f}%        {c['direta_S10']:>8}                     {100 * c['direta_S10'] / c['natural_sem_S10']:>+7.0f}%      {c['iluminados']:>8}  {c['visiveis']:>8}", flush=True)
gravar("diffuse_brightness.json", res)
