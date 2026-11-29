"""Satélites e estrelas visíveis pelo mesmo critério na noite de referência de 2040 (Tabela 7)."""
from comum import rodar, gravar

r = rodar("estrelas.js")
for e in r:
    print(e)
gravar("estrelas.json", r)
