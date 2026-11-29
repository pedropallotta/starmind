"""As três populações (2035, 2038 e 2040) na mesma noite do ano (Seção 4.1 do artigo).

As cenas do artigo são da lua nova de cada ano: 1º de setembro de 2035, 29 de agosto de 2038 e 7 de agosto de
2040. A fração visível muda de um ano para outro pela mistura de camadas, mas também pela data, porque a
declinação do Sol e a equação do tempo mudam a contagem das camadas heliossíncronas. Aqui as três populações
são contadas em 7 de agosto do seu ano, com a Lua apagada, para separar os dois efeitos.
"""
from comum import rodar, gravar, cenas, ler_html
from variantes import sem_lua, mesmo_dia_do_ano, por_camada

base = ler_html()
res = {}
casos = (("cenas do artigo (lua nova de cada ano)", None),
         ("cenas do artigo, Lua apagada", sem_lua(base)),
         ("todas em 7 de agosto, Lua apagada", mesmo_dia_do_ano(sem_lua(base))))
nomes = ("2035", "2038", "2040", "2040, amanhecer")
for nome, html in casos:
    c = cenas(rodar("contagem.js", html=html))
    res[nome] = {k: c[k] for k in nomes}
    print(nome)
    for k in nomes:
        print(f"   {k:<16} acima {c[k]['acima']:>6}  iluminados {c[k]['iluminados']:>6}  visíveis {c[k]['visiveis']:>6}", flush=True)
# por camada, na mesma noite do ano: 1+3+5, 2, 4 e 6
for nome, html in (("por camada, cenas do artigo", por_camada(base)), ("por camada, todas em 7 de agosto, Lua apagada", por_camada(mesmo_dia_do_ano(sem_lua(base))))):
    c = cenas(rodar("contagem.js", html=html))
    res[nome] = {k: dict(camadas_1_3_5=c[k]["acima"], camada_2=c[k]["iluminados"], camada_4=c[k]["acima30"], camada_6=c[k]["visiveis"]) for k in nomes}
    print(nome)
    for k in nomes:
        print("  ", k, res[nome][k], flush=True)
gravar("mesma_noite.json", res)
