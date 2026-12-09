"""The three populations (2035, 2038 and 2040) on the same night of the year (Section 4.1 of the paper).

The scenes of the paper are at the new moon of each year: 1 September 2035, 29 August 2038 and 7 August
2040. The visible fraction changes from one year to the next because of the shell mix, but also because of the date, since the
declination of the Sun and the equation of time change the count of the sun-synchronous shells. Here the three populations
are counted on 7 August of their year, with the Moon switched off, to separate the two effects.
"""
from common import rodar, gravar, cenas, ler_html
from variants import sem_lua, mesmo_dia_do_ano, por_camada

base = ler_html()
res = {}
casos = (("cenas do artigo (lua nova de cada ano)", None),
         ("cenas do artigo, Lua apagada", sem_lua(base)),
         ("todas em 7 de agosto, Lua apagada", mesmo_dia_do_ano(sem_lua(base))))
nomes = ("2035", "2038", "2040", "2040, amanhecer")
for nome, html in casos:
    c = cenas(rodar("count.js", html=html))
    res[nome] = {k: c[k] for k in nomes}
    print(nome)
    for k in nomes:
        print(f"   {k:<16} acima {c[k]['acima']:>6}  iluminados {c[k]['iluminados']:>6}  visíveis {c[k]['visiveis']:>6}", flush=True)
# per shell, on the same night of the year: 1+3+5, 2, 4 and 6
for nome, html in (("por camada, cenas do artigo", por_camada(base)), ("por camada, todas em 7 de agosto, Lua apagada", por_camada(mesmo_dia_do_ano(sem_lua(base))))):
    c = cenas(rodar("count.js", html=html))
    res[nome] = {k: dict(camadas_1_3_5=c[k]["acima"], camada_2=c[k]["iluminados"], camada_4=c[k]["acima30"], camada_6=c[k]["visiveis"]) for k in nomes}
    print(nome)
    for k in nomes:
        print("  ", k, res[nome][k], flush=True)
gravar("same_night.json", res)
