"""Validation of the sky background away from the zenith (Section 3.1): the distribution of twilight brightness over the sky,
computed by the simulation, compared with the measurements of Koomen et al. (1952) at Sacramento Peak and in Maryland.

The comparison is made relative to the zenith of the same table: magnitude difference between each direction and the zenith.
This way it depends neither on the absolute calibration of the measurements nor on the definition of the Sun altitude, and it isolates what
remained to be validated: whether the sky gets brighter or darker by the right amount away from the zenith.
"""
import math

from common import rodar, gravar, ler_html, cenas
from variants import sem_via_lactea, fundo_mais_claro
from data.koomen_1952 import TABELAS, P, CD_M2_POR_CD_FT2

ALTURAS = (-6, -9, -12, -15)
REGIAO = [(el, z) for el in (10, 30) for z in (90, 135, 180)]      # where most of the visible satellites are


def mag_cd(b_cd_ft2):
    """Candelas per square foot -> mag/arcsec² in the V band (10.8 × 10⁴ cd/m² for magnitude 0 per arcsec²)."""
    return 2.5 * math.log10(1.08e5 / (b_cd_ft2 * CD_M2_POR_CD_FT2))


def mag_s10(s):
    return 27.78 - 2.5 * math.log10(s)


def relativo_koomen(local, H, el, z):
    linha = TABELAS[local][z][H]
    return mag_cd(linha[P.index(el)]) - mag_cd(linha[P.index(90)])


res = {"simulacao": {}, "comparacao": []}
SEM_VL = sem_via_lactea(ler_html())
CASOS = (("ar típico", "", None), ("ar limpo", "?ar=limpo", None), ("ar típico, sem Via Láctea", "", SEM_VL), ("ar limpo, sem Via Láctea", "?ar=limpo", SEM_VL))
for ar, consulta, html in CASOS:
    sim = rodar("sky_off_zenith.js", html=html, consulta=consulta)
    res["simulacao"][ar] = sim
    els = sim["elevacoes"]
    por_h = {l["H"]: l for l in sim["linhas"]}
    for H in ALTURAS:
        l = por_h[H]
        zen = mag_s10(l["S10"]["0"][els.index(90)])
        print(f"\n{ar}, Sol a {H}° ({l['hora']}): zênite da simulação {zen:.2f} mag/arcsec²;"
              f" Koomen: Sacramento Peak {mag_cd(TABELAS['Sacramento Peak (2.800 m)'][0][H][5]):.2f}, Maryland {mag_cd(TABELAS['Maryland (30 m)'][0][H][5]):.2f}")
        print("  elev.  azim.   simulação   Sacramento Peak   Maryland     (magnitudes em relação ao zênite; negativo = mais claro)")
        for el in (10, 30, 50, 70):
            for z in (0, 45, 90, 135, 180):
                s = mag_s10(l["S10"][str(z)][els.index(el)]) - zen
                k1 = relativo_koomen("Sacramento Peak (2.800 m)", H, el, z)
                k2 = relativo_koomen("Maryland (30 m)", H, el, z)
                res["comparacao"].append(dict(ar=ar, H=H, elevacao=el, azimute=z, simulacao=round(s, 2), sacramento_peak=round(k1, 2), maryland=round(k2, 2)))
                if el in (10, 30):
                    print(f"  {el:>4}°  {z:>4}°   {s:+7.2f}      {k1:+7.2f}         {k2:+7.2f}")

print("\nDiferença (simulação − medição), em magnitudes, nas direções de 10° e 30° de elevação a 90°, 135° e 180° do Sol:")
res["resumo"] = []
for ar, _, _ in CASOS:
    for H in ALTURAS:
        for local, chave in (("Sacramento Peak (2.800 m)", "sacramento_peak"), ("Maryland (30 m)", "maryland")):
            d = [c["simulacao"] - c[chave] for c in res["comparacao"] if c["ar"] == ar and c["H"] == H and (c["elevacao"], c["azimute"]) in REGIAO]
            media, rms = sum(d) / len(d), math.sqrt(sum(x * x for x in d) / len(d))
            res["resumo"].append(dict(ar=ar, H=H, local=local, media=round(media, 2), rms=round(rms, 2), maior=round(max(d, key=abs), 2)))
            print(f"  {ar:26s} Sol {H:>4}°  {local:26s} média {media:+5.2f}  rms {rms:4.2f}  maior {max(d, key=abs):+5.2f}")

# what a brighter background away from the zenith would do to the 2040 dusk count
print()
print("Contagem de 2040 com o fundo do céu mais claro abaixo de 30° de elevação (só no critério de visibilidade):")
ref = cenas(rodar("count.js"))["2040"]["visiveis"]
res["efeito_na_contagem"] = [{"fundo_mais_claro_mag": 0.0, "visiveis_2040": ref, "diferenca_pct": 0.0}]
for d in (0.3, 0.6, 0.8):
    v = cenas(rodar("count.js", html=fundo_mais_claro(ler_html(), d)))["2040"]["visiveis"]
    res["efeito_na_contagem"].append({"fundo_mais_claro_mag": d, "visiveis_2040": v, "diferenca_pct": round(100 * (v / ref - 1), 1)})
    print(f"  {d} mag: {v} ({100 * (v / ref - 1):+.1f}%)   referência: {ref}")
gravar("sky_off_zenith.json", res)
