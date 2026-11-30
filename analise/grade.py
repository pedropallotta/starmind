"""Grade de latitudes e épocas do ano (Tabela 5 e Figura 11) e contagens por corte de magnitude."""
from comum import rodar, gravar, ler_html, RESULTADOS
from variantes import por_magnitude

base = rodar("grade.js")
mag = rodar("grade.js", html=por_magnitude(ler_html()), prefixo="window.__VARIANTE = true;\n")
gravar("grade.json", {
    "colunas": ["minuto desde o meio-dia solar", "altura do Sol (°)", "acima do horizonte", "iluminados", "iluminados acima de 30°", "visíveis a olho nu",
                "estrelas visíveis pelo critério", "estrelas m<3", "estrelas m<4", "estrelas m<5", "estrelas m<6"],
    "noites": base["out"],
    "colunas_por_magnitude": ["minuto desde o meio-dia solar", "altura do Sol (°)", "satélites m<3", "m<4", "m<5", "m<6"],
    "noites_por_magnitude": mag["out"]}, compacto=True)


def hs(m):
    """Minuto desde o meio-dia solar -> hora solar média."""
    return "%02d:%02d" % (((m + 720) % 1440) // 60, m % 60)


print("latitude  data        pico anoitecer   pico amanhecer   noite(h)  com satélites(h)  sem nenhum(h)")
for e in base["out"]:
    noite = [r for r in e["rows"] if r[1] < -0.833]
    p1 = max((r for r in noite if r[0] < 720), key=lambda r: r[5])
    p2 = max((r for r in noite if r[0] >= 720), key=lambda r: r[5])
    com = sum(1 for r in noite if r[5] > 0) * 5 / 60
    print(f"{e['lat']:>7}  {e['data']}  {p1[5]:>6} ({hs(p1[0])})   {p2[5]:>6} ({hs(p2[0])})   {len(noite) * 5 / 60:5.1f}     {com:5.1f}            {len(noite) * 5 / 60 - com:5.1f}")

# séries da Figura 11: junho e janeiro, quatro latitudes
col = {}
for e in base["out"]:
    mes = {"06": "jun", "01": "jan"}.get(e["data"][5:7])
    if mes:
        col[mes + str(abs(round(e["lat"])))] = {r[0]: r[5] for r in e["rows"]}
nomes = ["jun0", "jun14", "jun30", "jun50", "jan0", "jan14", "jan30", "jan50"]
linhas = ["min,hora," + ",".join(nomes)] + [f"{m},{hs(m)}," + ",".join(str(col[n][m]) for n in nomes) for m in range(0, 1441, 5)]
(RESULTADOS / "grade_latitudes.csv").write_text("\n".join(linhas) + "\n", encoding="utf-8", newline="\n")
print("gravado:", RESULTADOS / "grade_latitudes.csv")
