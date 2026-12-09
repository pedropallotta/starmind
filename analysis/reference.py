"""Reference scenario: scene counts (Table 4), sky background (Table 2), whole night (Figure 8),
shadow transition band and summed direct light of the satellites (Sections 2.3 and 2.4)."""
import datetime

from common import rodar, gravar, cenas, RESULTADOS

ref = {
    "contagens_ar_tipico": cenas(rodar("count.js")),
    "contagens_ar_limpo": cenas(rodar("count.js", consulta="?ar=limpo")),
    "fundo_do_ceu_S10": {"direcoes": ["zênite", "30° a leste", "15° a leste"],
                         "ar_tipico": rodar("sky_background.js"), "ar_limpo": rodar("sky_background.js", consulta="?ar=limpo")},
    "faixa_de_transicao_da_sombra": rodar("transition.js"),
    "luz_direta_por_elevacao": rodar("direct_light.js"),
}
for ar in ("contagens_ar_tipico", "contagens_ar_limpo"):
    print(ar)
    for c in ("2035", "2038", "2040", "2040, céu inteiro", "2040, meia-noite", "2040, amanhecer"):
        print("  ", c, ref[ar].get(c))
print("fundo do céu:", ref["fundo_do_ceu_S10"])
print("transição:", ref["faixa_de_transicao_da_sombra"][0])
for f in ref["luz_direta_por_elevacao"][0]["faixas"]:
    print("  ", f)
gravar("reference.json", ref)

n = rodar("night.js")


def hl(ms):
    """Local time (UTC−3), rounded to the nearest minute."""
    return datetime.datetime.fromtimestamp(ms / 1000 + 30, datetime.timezone.utc) - datetime.timedelta(hours=3)


base = hl(n["sunset"]).replace(hour=15, minute=0, second=0, microsecond=0)      # minutes counted from 15:00 local time
linhas = ["min,hora,visiveis,iluminados,sol"]
for r in n["rows"]:
    h = hl(r["t"])
    linhas.append(f"{(h - base).total_seconds() / 60 - 0.5:.1f},{h:%H:%M},{r['naked']},{r['above']},{r['el']}")
(RESULTADOS / "night_2040.csv").write_text("\n".join(linhas) + "\n", encoding="utf-8", newline="\n")

meio = (n["sunset"] + n["sunrise"]) / 2
tarde = [r for r in n["rows"] if r["t"] < meio]
manha = [r for r in n["rows"] if r["t"] >= meio]
p1, p2 = max(tarde, key=lambda r: r["naked"]), max(manha, key=lambda r: r["naked"])
v1, v2 = [r["t"] for r in tarde if r["naked"] > 0], [r["t"] for r in manha if r["naked"] > 0]
print(f"noite: pôr do sol {hl(n['sunset']):%H:%M}, nascer {hl(n['sunrise']):%H:%M}")
print(f"  picos: {p1['naked']} às {hl(p1['t']):%H:%M} e {p2['naked']} às {hl(p2['t']):%H:%M}")
print(f"  com satélites visíveis: de {hl(v1[0]):%H:%M} a {hl(v1[-1]):%H:%M} e de {hl(v2[0]):%H:%M} a {hl(v2[-1]):%H:%M}")
print("gravado:", RESULTADOS / "night_2040.csv")
