"""Validação do fundo do céu fora do zênite (Seção 3.1): a distribuição do brilho do crepúsculo pelo céu,
calculada pela simulação, comparada com as medições de Koomen et al. (1952) em Sacramento Peak e em Maryland.

A comparação é feita em relação ao zênite da mesma tabela: diferença de magnitude entre cada direção e o zênite.
Assim ela não depende da calibração absoluta das medições nem da definição da altura do Sol, e isola o que
faltava validar: se o céu fica mais claro ou mais escuro na medida certa ao sair do zênite.
"""
import math

from comum import rodar, gravar, ler_html, cenas
from variantes import sem_via_lactea, fundo_mais_claro
from dados.koomen_1952 import TABELAS, P, CD_M2_POR_CD_FT2

ALTURAS = (-6, -9, -12, -15)
REGIAO = [(el, z) for el in (10, 30) for z in (90, 135, 180)]      # onde está a maior parte dos satélites visíveis


def mag_cd(b_cd_ft2):
    """Candelas por pé quadrado -> mag/arcsec² na banda V (10,8 × 10⁴ cd/m² para magnitude 0 por arcsec²)."""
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
    sim = rodar("ceu_fora_do_zenite.js", html=html, consulta=consulta)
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

# o que um fundo mais claro fora do zênite faria com a contagem de 2040 ao anoitecer
print()
print("Contagem de 2040 com o fundo do céu mais claro abaixo de 30° de elevação (só no critério de visibilidade):")
ref = cenas(rodar("contagem.js"))["2040"]["visiveis"]
res["efeito_na_contagem"] = [{"fundo_mais_claro_mag": 0.0, "visiveis_2040": ref, "diferenca_pct": 0.0}]
for d in (0.3, 0.6, 0.8):
    v = cenas(rodar("contagem.js", html=fundo_mais_claro(ler_html(), d)))["2040"]["visiveis"]
    res["efeito_na_contagem"].append({"fundo_mais_claro_mag": d, "visiveis_2040": v, "diferenca_pct": round(100 * (v / ref - 1), 1)})
    print(f"  {d} mag: {v} ({100 * (v / ref - 1):+.1f}%)   referência: {ref}")
gravar("ceu_fora_do_zenite.json", res)
