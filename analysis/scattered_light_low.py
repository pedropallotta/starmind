"""Test of the satellite scattered-light module at low elevation (Section 3.3 of the paper).

The test in scattered_light.py puts the full Moon at 20° or more elevation and compares directions at 20° or more. Here the Moon
is near 20°, 15° and 10° (on the full-moon night, the script picks the instant closest to each target with the
Sun more than 20° below the horizon; the lowest elevation possible on that night is 12°), and the directions go down to
10°, where the plane-parallel atmosphere of the module is a coarser approximation and where more than a third of the visible
satellites are. The result also gives the elevation of the center of the map cell in which the module places the source. Three values per direction: the full
atmosphere model (spherical), the satellite module and the formula of Krisciunas and Schaefer (1991).
"""
import json

from common import rodar, gravar
from ks91 import ks91_s10

ALVOS, ELS = [20, 15, 10], [90, 60, 45, 30, 20, 15, 10]
lua = rodar("scattered_moon.js", prefixo="window.__LUA = " + json.dumps(dict(alvos=ALVOS, els=ELS)) + ";\n")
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
    """Median and extremes of module/full over the directions that satisfy cond(moon case, direction)."""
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
gravar("scattered_light_low.json", res)
