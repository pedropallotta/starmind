"""Teste do módulo da luz espalhada dos satélites a baixa elevação (Seção 3.3 do artigo).

O teste de luz_espalhada.py põe a Lua cheia a 20° ou mais de elevação e compara direções a 20° ou mais. Aqui a Lua
fica perto de 20°, 15° e 10° (o roteiro escolhe, na noite de lua cheia, o instante mais próximo de cada alvo com o
Sol a mais de 20° abaixo do horizonte; a menor elevação possível nessa noite é de 12°), e as direções descem até
10°, onde a atmosfera plana do módulo é uma aproximação mais grosseira e onde está mais de um terço dos satélites
visíveis. O resultado traz também a elevação do centro da célula do mapa em que o módulo põe a fonte. Três valores por direção: o modelo completo da
atmosfera (esférica), o módulo dos satélites e a fórmula de Krisciunas e Schaefer (1991).
"""
import json

from comum import rodar, gravar
from ks91 import ks91_s10

ALVOS, ELS = [20, 15, 10], [90, 60, 45, 30, 20, 15, 10]
lua = rodar("espalhada_lua.js", prefixo="window.__LUA = " + json.dumps(dict(alvos=ALVOS, els=ELS)) + ";\n")
res = {"lua": []}
print("Lua cheia baixa como fonte (S10); K&S = Krisciunas e Schaefer (1991)")
print("   Lua  elev.  âng.   modelo completo   módulo   K&S     módulo/completo   módulo/K&S")
for caso in lua:
    k = 1.0857 * caso["tauE"][1]
    sai = dict(sol=caso["sol"], lua_elevacao=caso["lua_el"], celula_elevacao=caso["celula_el"], fase=caso["fase"], extincao_mag=round(k, 3), direcoes=[])
    for d in caso["direcoes"]:
        ks = ks91_s10(caso["rel"], 90 - caso["lua_el"], 90 - d["el"], d["rho"], k)
        sai["direcoes"].append(dict(elevacao=d["el"], angulo_da_lua=d["rho"], modelo_completo_S10=d["completo"], modulo_S10=d["modulo"], ks91_S10=round(ks, 1),
                                    modulo_sobre_completo=round(d["modulo"] / d["completo"], 3), modulo_sobre_ks91=round(d["modulo"] / ks, 3),
                                    completo_sobre_ks91=round(d["completo"] / ks, 3)))
        print(f"   {caso['lua_el']:>4.0f}°  {d['el']:>3}°  {d['rho']:>5.1f}°  {d['completo']:>10.0f}      {d['modulo']:>7.0f}  {ks:>6.0f}      {d['modulo'] / d['completo']:>6.2f}          {d['modulo'] / ks:>6.2f}", flush=True)
    res["lua"].append(sai)


def resumo(nome, cond):
    """Mediana e extremos de módulo/completo nas direções que satisfazem cond(lua, direção)."""
    v = sorted(d["modulo_sobre_completo"] for c in res["lua"] for d in c["direcoes"] if cond(c, d))
    if not v:
        return
    res["resumo"][nome] = dict(mediana=v[len(v) // 2], minimo=v[0], maximo=v[-1], direcoes=len(v))
    print(f"   módulo / modelo completo, {nome}: mediana {v[len(v) // 2]:.2f}, de {v[0]:.2f} a {v[-1]:.2f} ({len(v)} direções)")


res["resumo"] = {}
resumo("todas as direções", lambda c, d: True)
resumo("direções a 20° ou mais", lambda c, d: d["elevacao"] >= 20)
resumo("direções a 15°", lambda c, d: d["elevacao"] == 15)
resumo("direções a 10°", lambda c, d: d["elevacao"] == 10)
for caso in res["lua"]:
    resumo(f"Lua a {caso['lua_elevacao']:.0f}° (célula a {caso['celula_elevacao']:.1f}°)", lambda c, d, e=caso["lua_elevacao"]: c["lua_elevacao"] == e)
resumo("direções a 10° ou 15°, a 60° ou mais da Lua", lambda c, d: d["elevacao"] <= 15 and d["angulo_da_lua"] >= 60)
resumo("direções a 10° ou 15°, a menos de 60° da Lua", lambda c, d: d["elevacao"] <= 15 and d["angulo_da_lua"] < 60)
gravar("luz_espalhada_baixa.json", res)
