"""Zenith sky background computed under the conditions of the measurement site (Section 3.1 of the paper).

Figure 5 compares the simulation made for the Chapada dos Veadeiros (1,172 m) with measurements from Paranal (2,635 m).
Here the sky is recomputed at the altitude and latitude of Paranal, without light pollution, so that the comparison is made
under equal conditions. The measurements are those of Patat, Ugolnikov and Postylyakov (2006), read from Figure 5.
"""
from common import rodar, gravar, ler_html
from variants import sem_via_lactea

# zenith at Paranal (mag/arcsec², V), by Sun altitude: the points of Figure 5
PARANAL = {-6: 13.30, -9: 17.00, -10: 18.01, -12: 19.67, -13: 20.34, -14: 20.89, -15: 21.32, -16: 21.41, -18: 21.51}
PARANAL_NOITE = (21.5, 21.9)
LOCAL = "window.__LOCAL = { lat: -24.627, lon: -70.404, h: 2.635, poluicao: false, relevo: 0 };"

base = ler_html()
casos = (("Chapada dos Veadeiros, ar típico (Figura 5)", "", "", None),
         ("Chapada dos Veadeiros, ar limpo (Figura 5)", "", "?ar=limpo", None),
         ("altitude e latitude de Paranal, ar limpo", LOCAL, "?ar=limpo", None),
         ("altitude e latitude de Paranal, ar típico", LOCAL, "", None),
         ("altitude e latitude de Paranal, ar limpo, sem a Via Láctea", LOCAL, "?ar=limpo", sem_via_lactea(base)))
res = {"paranal_medido": {"crepusculo": PARANAL, "noite": PARANAL_NOITE}}
for nome, prefixo, consulta, html in casos:
    r = rodar("sky_zenith_site.js", html=html, prefixo=prefixo, consulta=consulta)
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
gravar("sky_at_measurement_site.json", res)
