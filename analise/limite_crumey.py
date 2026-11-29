"""Limite do olho: a relação de Schaefer (1990), usada no artigo (Equação 6), contra o modelo de Crumey (2014).

A Equação 6 é a fórmula de Hecht (1947) no ramo escotópico. Crumey mostra que, entre 16 e 22,6 mag/arcsec²,
a curvatura dessa fórmula é contrária à dos dados de laboratório, e propõe outra, ajustada aos dados de Blackwell (1946),
com um fator de campo F que desloca a curva inteira. O roteiro compara as duas curvas e refaz as contagens das cenas
e das estrelas com o limite de Crumey, para F de 1,4 a 2,4 (a faixa que ele indica para observadores reais).
"""
import math

from comum import rodar, gravar, cenas, ler_html
from variantes import limite_crumey

FS = (1.4, 2.0, 2.4)
K_ZENITE = 0.25      # extinção no zênite com ar típico (mag): o limiar de Crumey já a inclui em F
CENAS = ("2035", "2038", "2040", "2040, amanhecer")


def schaefer(mu):
    return 7.93 - 5 * math.log10(10 ** (4.316 - mu / 5) + 1)


def crumey(mu, F):
    B = 10 ** ((12.58 - mu) / 2.5)
    q2, q4 = math.sqrt(B), B ** 0.25
    rt = math.sqrt(5.949e-8 * q2 - 2.389e-7 * q2 * q4 + 2.459e-7 * B) + 4.120e-4 * q4 - 4.225e-4 * q2
    return -2.5 * math.log10(F * rt * rt) - 13.99 + K_ZENITE


res = {"curvas": [], "cenas": [], "estrelas": []}
print("fundo do céu (mag/arcsec²)   Schaefer (1990)   " + "   ".join(f"Crumey F={F}" for F in FS))
for mu in (17, 18, 19, 19.5, 20, 20.5, 21, 21.3, 21.83, 22):
    c = [crumey(mu, F) for F in FS]
    res["curvas"].append(dict(fundo=mu, schaefer=round(schaefer(mu), 2), crumey=dict(zip(map(str, FS), [round(x, 2) for x in c]))))
    print(f"{mu:>22}        {schaefer(mu):>8.2f}        " + "        ".join(f"{x:>6.2f}" for x in c))

base = ler_html()
casos = [("Schaefer (1990), Equação 6", None)] + [(f"Crumey (2014), F = {F}", limite_crumey(base, F)) for F in FS]
ref = None
print()
print(f"{'limite do olho':32s} " + "  ".join(f"{c:>16s}" for c in CENAS))
for nome, html in casos:
    c = cenas(rodar("contagem.js", html=html))
    v = [c[k]["visiveis"] for k in CENAS]
    ref = ref or v
    res["cenas"].append(dict(caso=nome, visiveis=dict(zip(CENAS, v)), diferenca_pct=dict(zip(CENAS, [round(100 * (a / b - 1), 1) for a, b in zip(v, ref)]))))
    print(f"{nome:32s} " + "  ".join(f"{a:>7} ({100 * (a / b - 1):+5.1f}%)" for a, b in zip(v, ref)), flush=True)

print()
print(f"{'estrelas e satélites, 2040':32s}  instante             satélites  estrelas com satélites  estrelas sem satélites  razão  estrelas escondidas")
for nome, html in casos:
    for e in rodar("estrelas.js", html=html):
        if "Sol" not in e["nome"] and e["nome"] != "meia-noite":
            continue
        esc = 1 - e["estrelasCom"] / e["estrelasSem"] if e["estrelasSem"] else 0
        res["estrelas"].append(dict(caso=nome, **e, razao=round(e["satelites"] / max(e["estrelasCom"], 1), 1), escondidas_pct=round(100 * esc, 1)))
        print(f"{nome:32s}  {e['nome']:20s} {e['satelites']:>8}  {e['estrelasCom']:>10}  {e['estrelasSem']:>20}  {e['satelites'] / max(e['estrelasCom'], 1):>12.1f}  {100 * esc:>6.1f}%", flush=True)
gravar("limite_crumey.json", res)
