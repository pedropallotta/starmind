"""Diferença entre os picos do anoitecer e do amanhecer (Seção 4.4): efeito do local, separação por camada
e teste com os planos heliossíncronos presos ao Sol verdadeiro."""
from comum import rodar, gravar, ler_html
from variantes import por_camada

local = rodar("local.js")
for c in local["cfg"]:
    a, m = c["anoitecer"]["pico"], c["amanhecer"]["pico"]
    print(f"{c['nome']:30s} anoitecer {a['vis']:>6} ({a['h']})   amanhecer {m['vis']:>6} ({m['h']})")

html = por_camada(ler_html())
res = {"local": local, "por_camada": {}}
for nome, prefixo in (("sol_medio", ""), ("sol_verdadeiro", "window.__SOL_VERDADEIRO = true;\n")):
    r = rodar("camadas.js", html=html, prefixo=prefixo)
    res["por_camada"][nome] = r
    print("=====", nome, "(planos das camadas 2 e 6)")
    for e in r:
        for lado in ("anoitecer", "amanhecer"):
            p = e[lado]["pico"]
            print(f"  {e['data']}  eq. do tempo {e['equacaoDoTempo_min']:+6.1f} min  {lado:9s} {p['h']}  total {p['tot']:>6}"
                  f"  30°: {p['rand']:>6}  camada 2: {p['sso2']:>5}  camada 4: {p['drift4']:>5}  camada 6: {p['sso6']:>5}")
gravar("camadas.json", res)
