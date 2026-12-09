"""Satellites and stars visible by the same criterion on the 2040 reference night (Table 7)."""
from common import rodar, gravar

r = rodar("stars.js")
for e in r:
    print(e)
gravar("stars.json", r)
