"""Fundo do céu no zênite calculado nas condições do local das medições (Seção 3.1 do artigo).

A Figura 6 compara a simulação feita para a Chapada dos Veadeiros (1.172 m) com medições de Paranal (2.635 m).
Aqui o céu é recalculado na altitude e na latitude de Paranal, sem poluição luminosa, para a comparação ficar
em condições iguais. As medições são as de Patat, Ugolnikov e Postylyakov (2006), lidas da Figura 6.
"""
from comum import rodar, gravar, ler_html
from variantes import sem_via_lactea

# zênite em Paranal (mag/arcsec², V), por altura do Sol: os pontos da Figura 6
PARANAL = {-6: 13.30, -9: 17.00, -10: 18.01, -12: 19.67, -13: 20.34, -14: 20.89, -15: 21.32, -16: 21.41, -18: 21.51}
PARANAL_NOITE = (21.5, 21.9)
LOCAL = "window.__LOCAL = { lat: -24.627, lon: -70.404, h: 2.635, poluicao: false, relevo: 0 };"

base = ler_html()
casos = (("Chapada dos Veadeiros, ar típico (Figura 6)", "", "", None),
         ("Chapada dos Veadeiros, ar limpo (Figura 6)", "", "?ar=limpo", None),
         ("altitude e latitude de Paranal, ar limpo", LOCAL, "?ar=limpo", None),
         ("altitude e latitude de Paranal, ar típico", LOCAL, "", None),
         ("altitude e latitude de Paranal, ar limpo, sem a Via Láctea", LOCAL, "?ar=limpo", sem_via_lactea(base)))
res = {"paranal_medido": {"crepusculo": PARANAL, "noite": PARANAL_NOITE}}
for nome, prefixo, consulta, html in casos:
    r = rodar("ceu_zenite_local.js", html=html, prefixo=prefixo, consulta=consulta)
    difs = [v - PARANAL[s] for s, v in r["crepusculo"]]
    r["diferenca_para_paranal"] = [[s, round(v - PARANAL[s], 2)] for s, v in r["crepusculo"]]
    r["maior_diferenca"] = round(max(abs(d) for d in difs), 2)
    r["diferenca_media"] = round(sum(difs) / len(difs), 2)
    res[nome] = r
    print(nome)
    print("   Sol:        " + "  ".join(f"{s:>6}" for s, _ in r["crepusculo"]) + "   meia-noite")
    print("   simulação:  " + "  ".join(f"{v:>6.2f}" for _, v in r["crepusculo"]) + f"   {r['meia_noite']:.2f}")
    print("   − Paranal:  " + "  ".join(f"{d:>+6.2f}" for d in difs) + f"   (medido: {PARANAL_NOITE[0]} a {PARANAL_NOITE[1]})")
    print(f"   maior diferença {r['maior_diferenca']:.2f} mag; média {r['diferenca_media']:+.2f} mag", flush=True)
gravar("ceu_no_local_das_medicoes.json", res)
