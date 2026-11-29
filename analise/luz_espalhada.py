"""Teste do módulo da luz espalhada dos satélites (Seção 3.3 do artigo).

O módulo (FS_GLOW no Starmind.html) soma a luz dos satélites em 32 × 32 células do céu e calcula, numa atmosfera
plana, o espalhamento simples e o múltiplo (com a luz refletida pelo solo, pela mesma tabela do modelo do céu).
Até a versão 4dd177b ele tinha só o espalhamento simples, e este teste mostrou que dava cerca de 40% do valor do
modelo completo longe da fonte. Três conferências e uma medida de sensibilidade:

1. Lua cheia como fonte única: o módulo contra o modelo completo da atmosfera da própria simulação
   (espalhamento múltiplo, atmosfera esférica) e contra a fórmula empírica de Krisciunas e Schaefer (1991).
2. Satélites do cenário de referência (anoitecer de 2040, Sol a −14° e a −21°): o módulo contra a fórmula de
   Krisciunas e Schaefer aplicada ao mesmo mapa de luz direta, que é o método de Hainaut (2026).
3. Satélite de Hainaut (magnitude 5 a 550 km, sem fase), Sol a −21°: frações do céu escuro e contagem de
   magnitude < 7, ao lado dos valores da tabela 1 daquele artigo (a constelação dele é outra).
"""
import math

from comum import rodar, gravar, ler_html
from comum import cenas
from variantes import satelite_v550, luz_espalhada_vezes, luz_espalhada_so_simples
from ks91 import ks91_s10

S10_POR_SR = 10 ** (-0.4 * (10 + 26.74)) / (math.pi / 180) ** 2      # 1 S10 em unidades da irradiância solar em V, por esferorradiano
CEU_ESCURO_S10 = 10 ** (0.4 * (27.782 - 22.0))                      # 22 mag/arcsec², a referência de Hainaut (205 S10)


def vetor(el, az):
    """Direção no referencial do mapa: x = oeste (−leste), y = norte, z = zênite."""
    e, a = math.radians(el), math.radians(az)
    return (-math.cos(e) * math.sin(a), math.cos(e) * math.cos(a), math.sin(e))


def celulas(mapa):
    """(valor, distância zenital em graus, direção, ângulo sólido) de cada célula do mapa de 32 × 32."""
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
        total += ks91_s10(v, z, 90 - el, max(rho, 3.0), k)             # o módulo também limita o ângulo a 3°
    return total


def direta_local(mapa, el, az):
    """Luz direta por unidade de ângulo sólido (S10) na vizinhança de 3 × 3 células de uma direção."""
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

# 1. Lua cheia
lua = rodar("espalhada_lua.js")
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
# a fórmula de K&S subestima o aerossol a menos de ~10° da fonte e não foi ajustada perto dela: resumos por ângulo
for chave in ("completo_sobre_ks91", "modulo_sobre_completo", "modulo_sobre_ks91"):
    for faixa, cond in (("a menos de 35° da Lua", lambda d: d["angulo_da_lua"] < 35), ("de 35° a 60° da Lua", lambda d: 35 <= d["angulo_da_lua"] < 60), ("a 60° ou mais da Lua", lambda d: d["angulo_da_lua"] >= 60),
                        ("a 25° ou mais da Lua", lambda d: d["angulo_da_lua"] >= 25)):
        v = sorted(d[chave] for d in tudo if cond(d))
        print(f"   {chave}, {faixa}: mediana {v[len(v) // 2]:.2f}, de {v[0]:.2f} a {v[-1]:.2f} ({len(v)} direções)")
        res[f"lua_cheia_{chave}_{faixa}"] = dict(mediana=v[len(v) // 2], minimo=v[0], maximo=v[-1], direcoes=len(v))

# 2 e 3. Satélites: AI1 de referência e satélite de Hainaut
base = ler_html()
for nome, html in (("AI1 (referência)", None), ("satélite de Hainaut (magnitude 5 a 550 km)", satelite_v550(base, 5.0))):
    r = rodar("espalhada_mapa.js", html=html)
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
# 4. Sensibilidade: a luz espalhada dos satélites multiplicada por um fator, nas cenas e nas estrelas
res["sensibilidade"] = {}
print()
print("Luz espalhada dos satélites multiplicada por um fator")
for fator in (1.0, 0.0, 0.5, 1.5, 2.0):       # 0 = só o espalhamento simples, como no módulo antigo
    html = None if fator == 1.0 else luz_espalhada_so_simples(base) if fator == 0.0 else luz_espalhada_vezes(base, fator)
    c = cenas(rodar("contagem.js", html=html))
    e = rodar("estrelas.js", html=html)
    f = rodar("fundo_ceu.js", html=html)
    res["sensibilidade"]["só espalhamento simples" if fator == 0.0 else f"{fator:g}"] = dict(visiveis={k: c[k]["visiveis"] for k in ("2035", "2038", "2040", "2040, amanhecer")}, estrelas=e, fundo_S10=f)
    print(f"  × {fator:g}: visíveis", {k: c[k]["visiveis"] for k in ("2035", "2038", "2040", "2040, amanhecer")}, "fundo", f["com"],
          "estrelas (com/sem):", [(x["nome"], x["estrelasCom"], x["estrelasSem"]) for x in e if "Sol" in x["nome"]], flush=True)
res["hainaut_2026_tabela_1_SXODC-5"] = {"direta_zenite": 0.037, "direta_30": 0.095, "espalhada_zenite": 6.8e-3, "espalhada_30": 9.4e-3, "mag7": "perto de 2.000"}
gravar("luz_espalhada.json", res)
