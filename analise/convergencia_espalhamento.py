"""Convergência do espalhamento múltiplo do céu com o número de direções da integral (Seção 3.1 do artigo).

O modelo usa 24 × 24 = 576 direções. Uma versão anterior, com 64, deixava o crepúsculo cerca de 1 magnitude
escuro demais. O roteiro refaz o zênite da Chapada com 8 × 8, 16 × 16, 24 × 24, 32 × 32 e 48 × 48 direções.
"""
from comum import rodar, gravar, ler_html
from variantes import direcoes_do_espalhamento_multiplo

base = ler_html()
res = {}
for lado in (8, 16, 24, 32, 48):
    r = rodar("ceu_zenite_local.js", html=None if lado == 24 else direcoes_do_espalhamento_multiplo(base, lado))
    res[str(lado * lado)] = r
    print(f"{lado * lado:>5} direções: " + "  ".join(f"{v:>6.2f}" for _, v in r["crepusculo"]) + f"   meia-noite {r['meia_noite']:.2f}", flush=True)
ref = dict(res["2304"]["crepusculo"])
for n, r in res.items():
    r["maior_diferenca_para_2304"] = round(max(abs(v - ref[s]) for s, v in r["crepusculo"]), 3)
    print(n, "direções: maior diferença para 2.304 direções:", r["maior_diferenca_para_2304"], "mag")
gravar("convergencia_espalhamento.json", res)
