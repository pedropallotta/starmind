"""Test of the satellite scattered-light module (Section 3.3 of the paper).

The module (FS_GLOW in Starmind.html) sums the satellite light in 32 × 32 sky cells and computes, in a plane-parallel
atmosphere, single and multiple scattering (with the light reflected by the ground, from the same table as the sky model).
Up to version 4dd177b it had only single scattering, and this test showed that it gave about 40% of the value of the
full model far from the source. Three checks and one sensitivity measurement:

1. Full Moon as the only source: the module versus the full atmosphere model of the simulation itself
   (multiple scattering, spherical atmosphere) and versus the empirical formula of Krisciunas and Schaefer (1991).
2. Satellites of the reference scenario (2040 dusk, Sun at −14° and at −21°): the module versus the formula of
   Krisciunas and Schaefer applied to the same direct-light map, which is the method of Hainaut (2026).
3. Hainaut's satellite (magnitude 5 at 550 km, no phase dependence), Sun at −21°: fractions of the dark sky and count of
   magnitude < 7, alongside the values of Table 1 of that paper (his constellation is a different one).
"""
import math

from common import rodar, gravar, ler_html
from common import cenas
from variants import satelite_v550, luz_espalhada_vezes, luz_espalhada_so_simples
from ks91 import ks91_s10

S10_POR_SR = 10 ** (-0.4 * (10 + 26.74)) / (math.pi / 180) ** 2      # 1 S10 in units of the solar irradiance in V, per steradian
CEU_ESCURO_S10 = 10 ** (0.4 * (27.782 - 22.0))                      # 22 mag/arcsec², the reference of Hainaut (205 S10)


def vetor(el, az):
    """Direction in the map frame: x = west (−east), y = north, z = zenith."""
    e, a = math.radians(el), math.radians(az)
    return (-math.cos(e) * math.sin(a), math.cos(e) * math.cos(a), math.sin(e))


def celulas(mapa):
    """(value, zenith distance in degrees, direction, solid angle) of each cell of the 32 × 32 map."""
    for cy in range(32):
        for cx in range(32):
            v = mapa[cy * 32 + cx]
            px, py = (cx + 0.5) / 16 - 1, (cy + 0.5) / 16 - 1
            l = math.hypot(px, py)
            if l > 1:
                continue
            th = l * math.pi / 2
            d = (math.sin(th) * px / l, math.sin(th) * py / l, math.cos(th)) if l > 1e-9 else (0.0, 0.0, 1.0)
            omega = (math.pi / 2) ** 2 / 256 * (math.sin(th) / th if th > 1e-9 else 1.0)
            yield v, math.degrees(th), d, omega, cx, cy


def ks91_do_mapa(mapa, el, az, k):
    alvo = vetor(el, az)
    total = 0.0
    for v, z, d, _, _, _ in celulas(mapa):
        if v <= 0:
            continue
        rho = math.degrees(math.acos(max(-1.0, min(1.0, sum(a * b for a, b in zip(alvo, d))))))
        total += ks91_s10(v, z, 90 - el, max(rho, 3.0), k)             # the module also limits the angle to 3°
    return total


def direta_local(mapa, el, az):
    """Direct light per unit solid angle (S10) in the 3 × 3 cell neighborhood of a direction."""
    fr = (90 - el) / 90
    cx = min(int((0.5 - 0.5 * fr * math.sin(math.radians(az))) * 32), 31)
    cy = min(int((0.5 + 0.5 * fr * math.cos(math.radians(az))) * 32), 31)
    luz = area = 0.0
    for v, _, _, omega, x, y in celulas(mapa):
        if abs(x - cx) <= 1 and abs(y - cy) <= 1:
            luz += v
            area += omega
    return luz / area / S10_POR_SR


res = {}

# 1. Full Moon
lua = rodar("scattered_moon.js")
res["lua_cheia"] = []
print("1. Lua cheia como fonte (S10); K&S = Krisciunas e Schaefer (1991)")
print("   Lua  elev.  âng.   modelo completo   módulo   K&S     módulo/completo   módulo/K&S")
for caso in lua:
    k = 1.0857 * caso["tauE"][1]
    sai = dict(sol=caso["sol"], lua_elevacao=caso["lua_el"], fase=caso["fase"], extincao_mag=round(k, 3), direcoes=[])
    for d in caso["direcoes"]:
        ks = ks91_s10(caso["rel"], 90 - caso["lua_el"], 90 - d["el"], d["rho"], k)
        sai["direcoes"].append(dict(elevacao=d["el"], angulo_da_lua=d["rho"], modelo_completo_S10=d["completo"], modulo_S10=d["modulo"], ks91_S10=round(ks, 1),
                                    modulo_sobre_completo=round(d["modulo"] / d["completo"], 3), modulo_sobre_ks91=round(d["modulo"] / ks, 3),
                                    completo_sobre_ks91=round(d["completo"] / ks, 3)))
        print(f"   {caso['lua_el']:>4.0f}°  {d['el']:>3}°  {d['rho']:>5.1f}°  {d['completo']:>10.0f}      {d['modulo']:>7.0f}  {ks:>6.0f}      {d['modulo'] / d['completo']:>6.2f}          {d['modulo'] / ks:>6.2f}", flush=True)
    res["lua_cheia"].append(sai)
tudo = [d for c in res["lua_cheia"] for d in c["direcoes"]]
for nome, chave in (("módulo / modelo completo", "modulo_sobre_completo"), ("módulo / K&S", "modulo_sobre_ks91")):
    v = sorted(d[chave] for d in tudo)
    print(f"   {nome}: mediana {v[len(v) // 2]:.2f}, de {v[0]:.2f} a {v[-1]:.2f} ({len(v)} direções)")
    res["lua_cheia_resumo_" + chave] = dict(mediana=v[len(v) // 2], minimo=v[0], maximo=v[-1], direcoes=len(v))
# the K&S formula underestimates aerosol within ~10° of the source and was not fitted close to it: summaries by angle
for chave in ("completo_sobre_ks91", "modulo_sobre_completo", "modulo_sobre_ks91"):
    for faixa, cond in (("a menos de 35° da Lua", lambda d: d["angulo_da_lua"] < 35), ("de 35° a 60° da Lua", lambda d: 35 <= d["angulo_da_lua"] < 60), ("a 60° ou mais da Lua", lambda d: d["angulo_da_lua"] >= 60),
                        ("a 25° ou mais da Lua", lambda d: d["angulo_da_lua"] >= 25)):
        v = sorted(d[chave] for d in tudo if cond(d))
        print(f"   {chave}, {faixa}: mediana {v[len(v) // 2]:.2f}, de {v[0]:.2f} a {v[-1]:.2f} ({len(v)} direções)")
        res[f"lua_cheia_{chave}_{faixa}"] = dict(mediana=v[len(v) // 2], minimo=v[0], maximo=v[-1], direcoes=len(v))

# 2 and 3. Satellites: reference AI1 and Hainaut's satellite
base = ler_html()
for nome, html in (("AI1 (referência)", None), ("satélite de Hainaut (magnitude 5 a 550 km)", satelite_v550(base, 5.0))):
    r = rodar("scattered_map.js", html=html)
    res[nome] = []
    print()
    print(nome)
    for inst in r:
        mapa = inst.pop("mapa")
        k = 1.0857 * inst["tauE"][1]
        media_direta = sum(v for v, *_ in celulas(mapa)) / (2 * math.pi) / S10_POR_SR
        inst["extincao_mag"] = round(k, 3)
        inst["direta_media_do_ceu_S10"] = round(media_direta, 1)
        print(f"  {inst['instante']}: iluminados {inst['iluminados']}, magnitude < 7 sem extinção {inst['mag7_sem_extincao']}, com extinção {inst['mag7_com_extincao']}, visíveis {inst['visiveis']}; luz direta média do céu {media_direta:.0f} S10")
        for d in inst["direcoes"]:
            d["ks91_S10"] = round(ks91_do_mapa(mapa, d["el"], d["az"], k), 2)
            d["ks91_k0125_S10"] = round(ks91_do_mapa(mapa, d["el"], d["az"], 0.125), 2)
            d["direta_local_S10"] = round(direta_local(mapa, d["el"], d["az"]), 1)
            d["espalhada_fracao_do_ceu_escuro"] = round(d["espalhada_S10"] / CEU_ESCURO_S10, 5)
            d["direta_local_fracao_do_ceu_escuro"] = round(d["direta_local_S10"] / CEU_ESCURO_S10, 4)
            print(f"    {d['nome']:<30} natural {d['natural_S10']:>6.0f}  espalhada: módulo {d['espalhada_S10']:>7.2f}  K&S {d['ks91_S10']:>7.2f} (k = 0,125: {d['ks91_k0125_S10']:.2f})  "
                  f"módulo/K&S {d['espalhada_S10'] / d['ks91_S10']:.2f}   direta local {d['direta_local_S10']:>7.1f}   frações do céu de 22 mag: espalhada {d['espalhada_fracao_do_ceu_escuro']:.4f}, direta {d['direta_local_fracao_do_ceu_escuro']:.3f}", flush=True)
        res[nome].append(inst)
# 4. Sensitivity: the satellite scattered light multiplied by a factor, in the scenes and in the stars
res["sensibilidade"] = {}
print()
print("Luz espalhada dos satélites multiplicada por um fator")
for fator in (1.0, 0.0, 0.5, 1.5, 2.0):       # 0 = single scattering only, as in the old module
    html = None if fator == 1.0 else luz_espalhada_so_simples(base) if fator == 0.0 else luz_espalhada_vezes(base, fator)
    c = cenas(rodar("count.js", html=html))
    e = rodar("stars.js", html=html)
    f = rodar("sky_background.js", html=html)
    res["sensibilidade"]["só espalhamento simples" if fator == 0.0 else f"{fator:g}"] = dict(visiveis={k: c[k]["visiveis"] for k in ("2035", "2038", "2040", "2040, amanhecer")}, estrelas=e, fundo_S10=f)
    print(f"  × {fator:g}: visíveis", {k: c[k]["visiveis"] for k in ("2035", "2038", "2040", "2040, amanhecer")}, "fundo", f["com"],
          "estrelas (com/sem):", [(x["nome"], x["estrelasCom"], x["estrelasSem"]) for x in e if "Sol" in x["nome"]], flush=True)
res["hainaut_2026_tabela_1_SXODC-5"] = {"direta_zenite": 0.037, "direta_30": 0.095, "espalhada_zenite": 6.8e-3, "espalhada_30": 9.4e-3, "mag7": "perto de 2.000"}
gravar("scattered_light.json", res)
