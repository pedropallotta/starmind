"""Variantes do modelo, feitas por troca de texto no Starmind.html (ver comum.trocar)."""
import math

from comum import trocar

# linha do shader que devolve as quatro somas da contagem
CONTAGEM = "vCnt = vec4(1.0, lit ? 1.0 : 0.0, lit && sinEl > 0.5 ? 1.0 : 0.0, seen ? 1.0 : 0.0);"
RADIADOR = "  Ies += RHO_RAD * A_RAD * abs(dot(ya, v)) * radFactor(rs) * down / PI;"
PLANOS = 'const LTAN_PADRAO = "p10";'
DD = "ltan = 18 + 0.75 * Math.sqrt("


def por_magnitude(html):
    """A contagem passa a devolver os satélites com m < 3, 4, 5 e 6 (magnitude já com extinção), acima do relevo."""
    return trocar(html, CONTAGEM, "vCnt = (mask > 0.5 ? 1.0 : 0.0) * vec4(m < 3.0 ? 1.0 : 0.0, m < 4.0 ? 1.0 : 0.0, m < 5.0 ? 1.0 : 0.0, m < 6.0 ? 1.0 : 0.0);")


def por_camada(html, sat_max=1000000):
    """A contagem passa a devolver os visíveis por camada: 1+3+5 (planos sorteados), 2, 4 e 6.

    No genConstellation, camada = bloco * 2 + (i % 2), com o bloco dado por satBlock (frações BLK_LIM).
    """
    b0, b1 = round(0.166828 * sat_max), round(0.579650 * sat_max)
    assert "const BLK_LIM = [0.166828, 0.579650];" in html
    return trocar(html, CONTAGEM,
                  f"int blk = gl_VertexID < {b0} ? 0 : gl_VertexID < {b1} ? 1 : 2; bool odd = (gl_VertexID % 2) == 1; float sv = seen ? 1.0 : 0.0; "
                  "vCnt = sv * vec4(odd ? 0.0 : 1.0, (odd && blk == 0) ? 1.0 : 0.0, (odd && blk == 1) ? 1.0 : 0.0, (odd && blk == 2) ? 1.0 : 0.0);")


def esfera160(html):
    """Satélite como esfera lambertiana de 160 m² (área × albedo), sem luz da Terra: o modelo de Boley, Lawler e Rein (2026)."""
    fim = "      Ies += Fm * A_ARR * nv * EARTH_ALB * mus / PI;\n    }\n  }\n}"
    s = trocar(html, "  Isun = Idif + Ispec + Ibus;", "  Isun = 160.0 / PI * sphereLambert(nv);")
    return trocar(s, fim, fim[:-1] + "  Ies = 0.0;\n}")


def painel_fora20(html):
    """Normal do painel 20° fora do Sol, em direção ao nadir: a hipótese de Jangid et al. (2026)."""
    s = trocar(html, "  vec3 n = uSun;                              // normal da face das células\n  float nv = dot(n, v);                       // cosseno do ângulo de fase",
               "  vec3 yq, zq; satFrame(r, yq, zq);\n  const float OFF = 0.3490659;\n  vec3 n = normalize(cos(OFF) * uSun - sin(OFF) * zq);   // normal 20° fora do Sol, para o nadir\n  float nv = dot(n, v);                       // cosseno do ângulo de visada\n  float sv = dot(uSun, v);                    // cosseno do ângulo de fase")
    s = trocar(s, "  float Idif = RHO_ARR * A_ARR * max(nv, 0.0) / PI;", "  float Idif = RHO_ARR * A_ARR * cos(OFF) * max(nv, 0.0) / PI;")
    s = trocar(s, "  float ch2 = max(0.5 * (1.0 + nv), 1e-4);    // cos² do ângulo do semivetor",
               "  float chh = max(dot(normalize(uSun + v), n), 0.0);\n  float ch2 = max(chh * chh, 1e-4);    // cos² do ângulo entre o semivetor e a normal")
    i0, i1 = s.index("void satPhot("), s.index("const VS_SAT")
    s = s[:i0] + trocar(s[i0:i1], "  float Fs = F0 + (1.0 - F0) * pow(1.0 - sqrt(ch2), 5.0);",
                        "  float Fs = F0 + (1.0 - F0) * pow(1.0 - sqrt(max(0.5 * (1.0 + sv), 0.0)), 5.0);") + s[i1:]
    return trocar(s, "  float Ibus = RHO_BUS * (A_BUS / PI) * sphereLambert(nv);", "  float Ibus = RHO_BUS * (A_BUS / PI) * sphereLambert(sv);")


def radiador_desalinhado(html, graus):
    """Uma face do radiador recebe o Sol com incidência rasante de `graus`; metade dos observadores a vê."""
    seno = "%.5f" % math.sin(math.radians(graus))
    return trocar(html, RADIADOR, RADIADOR + "\n  Isun += RHO_RAD * A_RAD * " + seno + " * max(dot(ya, v), 0.0) / PI;")


def corpo_cubo(html):
    """Corpo como cubo de 4,5 m com uma face voltada para o Sol (o do modelo geométrico), em vez de esfera de 30 m² de seção.
    Só a face voltada para o Sol recebe luz solar: quem vê o satélite por trás não vê o corpo iluminado pelo Sol.
    A esfera equivale ao mesmo corpo com orientação qualquer; o cubo alinhado é o caso extremo. A luz da Terra continua igual."""
    return trocar(html, "  float Ibus = RHO_BUS * (A_BUS / PI) * sphereLambert(nv);", "  float Ibus = RHO_BUS * (20.25 / PI) * max(nv, 0.0);")


def sem_via_lactea(html):
    """Fundo do céu sem a Via Láctea (a luz zodiacal, o airglow e a luz estelar difusa continuam)."""
    return trocar(html, "    vec3 bg = milkyWay(d) + zodiacal(d, s) + md;", "    vec3 bg = zodiacal(d, s) + md;")


def fundo_mais_claro(html, delta_mag):
    """Fundo do céu mais claro só no critério de visibilidade: delta_mag abaixo de 30° de elevação,
    diminuindo em linha reta até zero no zênite. Mede o efeito de um erro do fundo do céu fora do zênite."""
    a = "    float sb = -2.5 * log10f(skyLum * 2.35e-11 / 1.8504) - 26.74;"
    b = "    sb -= %.3f * clamp((1.5707963 - asin(clamp(sinEl, 0.0, 1.0))) / 1.0471976, 0.0, 1.0);" % delta_mag
    return trocar(html, a, a + chr(10) + b)


def painel_laboratorio(html, modo):
    """Painel com a curva de reflexão medida em laboratório no painel do Starlink v1.5 (Fankhauser, Tyson e Askari, 2023),
    no lugar da placa difusa com reflexo de vidro. No AI1 a luz incide pela normal, e a curva só depende do ângulo de fase.

    modo "tabela": a curva medida a 5° de incidência, por grau de afastamento do reflexo (média dos dois lados);
    modo "ajuste": o ajuste binomial dos autores, que eles mesmos dizem não reproduzir o pico do reflexo.
    A luz da Terra sobre a face das células continua difusa, com o albedo equivalente da curva (0,009).
    """
    if modo == "tabela":
        import numpy as np
        from comum import AQUI
        a = np.loadtxt(AQUI / "starlink" / "dados" / "solar_array_brdf.csv", comments="#")
        s = a[a[:, 0] == 5.0]
        afast = np.abs(s[:, 2] - 5.0)
        tab = [float(np.mean(s[np.isclose(afast, k)][:, 4])) for k in range(86)]
        func = ("const float LABP[86] = float[86](" + ", ".join("%.6g" % x if "." in "%.6g" % x or "e" in "%.6g" % x else "%.6g.0" % x for x in tab) + ");\n"
                "float labPainel(float c) {\n  float x = min(degrees(acos(clamp(c, 0.0, 1.0))), 85.0);\n  int i = int(floor(x));\n"
                "  return mix(LABP[i], LABP[min(i + 1, 85)], fract(x));\n}\n")
    else:
        func = ("float labPainel(float c) {\n  float D2 = max(1.0 - c * c, 0.0);\n"
                "  float l = 0.534 - 20.409 * sqrt(D2) + 0.5 * (-527.765 * log10f(1.0 + D2 / 27.0) + 1000.0 * log10f(1.0 + D2 / 9.0)"
                " - 676.579 * log10f(1.0 + D2 / 3.0) + 430.596 * log10f(1.0 + D2) - 175.806 * log10f(1.0 + 3.0 * D2) + 57.879 * log10f(1.0 + 9.0 * D2));\n"
                "  return pow(10.0, l);\n}\n")
    s = trocar(html, "void satPhot(vec3 r, vec3 v, out float Isun, out float Ies) {", func + "void satPhot(vec3 r, vec3 v, out float Isun, out float Ies) {")
    s = trocar(s, "  float Idif = RHO_ARR * A_ARR * max(nv, 0.0) / PI;", "  float Idif = A_ARR * labPainel(nv) * max(nv, 0.0);")
    s = trocar(s, "  float Ispec = nv > 0.0 ? A_ARR * Fs * D * 0.25 : 0.0;", "  float Ispec = 0.0;")
    return trocar(s, "RHO_ARR: 0.05,", "RHO_ARR: 0.009,")


def apontamento_disperso(html, sigma_graus, com_radiador=True):
    """Cada satélite com um erro de apontamento próprio, fixo, sorteado pelo índice: dois ângulos gaussianos de desvio
    padrão sigma, um em torno do eixo vertical (guinada) e outro em torno do eixo das asas (arfagem).

    A normal do painel deixa de apontar exatamente para o Sol. A guinada também tira o radiador do alinhamento:
    a face que passa a ver o Sol recebe a luz com incidência igual ao ângulo de guinada (com_radiador=False desliga isso).
    A forma 3D dos vizinhos na vista de órbita não é alterada.
    """
    sig = "%.6f" % math.radians(sigma_graus)
    s = trocar(html, "void satPhot(vec3 r, vec3 v, out float Isun, out float Ies) {",
               "vec2 gPert = vec2(0.0);      // erro de apontamento do satélite (rad): guinada, arfagem\nvoid satPhot(vec3 r, vec3 v, out float Isun, out float Ies) {")
    s = trocar(s, "  satPhot(r, -dir, Isun, Ies);",
               "  {\n    uint hs = uint(gl_VertexID) * 747796405u + 2891336453u;\n"
               "    hs = ((hs >> ((hs >> 28u) + 4u)) ^ hs) * 277803737u; hs = (hs >> 22u) ^ hs;\n"
               "    float u1 = (float(hs & 0xFFFFu) + 0.5) / 65536.0, u2 = float(hs >> 16u) / 65536.0;\n"
               "    gPert = " + sig + " * sqrt(-2.0 * log(u1)) * vec2(cos(6.2831853 * u2), sin(6.2831853 * u2));\n  }\n"
               "  satPhot(r, -dir, Isun, Ies);")
    s = trocar(s, "  vec3 n = uSun;                              // normal da face das células\n  float nv = dot(n, v);                       // cosseno do ângulo de fase",
               "  vec3 yq, zq; satFrame(r, yq, zq);\n  vec3 n = normalize(uSun + tan(gPert.x) * yq + tan(gPert.y) * zq);   // normal com o erro de apontamento\n"
               "  float nv = dot(n, v);                       // cosseno do ângulo de visada\n  float sv = dot(uSun, v);                    // cosseno do ângulo de fase\n"
               "  float ns = dot(n, uSun);                    // cosseno da incidência do Sol")
    s = trocar(s, "  float Idif = RHO_ARR * A_ARR * max(nv, 0.0) / PI;", "  float Idif = RHO_ARR * A_ARR * ns * max(nv, 0.0) / PI;")
    s = trocar(s, "  float ch2 = max(0.5 * (1.0 + nv), 1e-4);    // cos² do ângulo do semivetor",
               "  float chh = max(dot(normalize(uSun + v), n), 0.0);\n  float ch2 = max(chh * chh, 1e-4);    // cos² do ângulo entre o semivetor e a normal")
    i0, i1 = s.index("void satPhot("), s.index("const VS_SAT")
    s = s[:i0] + trocar(s[i0:i1], "  float Fs = F0 + (1.0 - F0) * pow(1.0 - sqrt(ch2), 5.0);",
                        "  float Fs = F0 + (1.0 - F0) * pow(1.0 - sqrt(max(0.5 * (1.0 + sv), 0.0)), 5.0);") + s[i1:]
    s = trocar(s, "  float Ibus = RHO_BUS * (A_BUS / PI) * sphereLambert(nv);", "  float Ibus = RHO_BUS * (A_BUS / PI) * sphereLambert(sv);")
    if com_radiador:
        s = trocar(s, "  Isun = Idif + Ispec + Ibus;",
                   "  Isun = Idif + Ispec + Ibus;\n"
                   "  {   // radiador fora do alinhamento: a face voltada para o Sol recebe a luz com incidência igual à guinada\n"
                   "    vec3 yr = normalize(cos(gPert.x) * yq - sin(gPert.x) * uSun);\n    float sr = dot(yr, uSun);\n    vec3 nl = sr > 0.0 ? yr : -yr;\n"
                   "    Isun += RHO_RAD * A_RAD * abs(sr) * max(dot(nl, v), 0.0) / PI;\n  }")
    return s


def extincao_kasten_young(html, k):
    """Na contagem por magnitude, troca a extinção da simulação por k magnitudes por massa de ar,
    com a massa de ar de Kasten e Young (1989), como em Boley, Lawler e Rein (2026), que usam k = 0,15."""
    a = "    float m = -26.74 - 2.5 * log10f(max(dot(E, LUMW), 1e-30) / 1.8504);"
    b = ("    vec3 E0 = uEsun * (Ts * Isun + Ies) * uMitig / (dm * dm);      // sem a extinção da simulação" + chr(10)
         + "    float eld = degrees(asin(clamp(sinEl, 0.0, 1.0)));" + chr(10)
         + "    float m = -26.74 - 2.5 * log10f(max(dot(E0, LUMW), 1e-30) / 1.8504) + %.3f / (sinEl + 0.50572 * pow(eld + 6.07995, -1.6364));" % k)
    return trocar(html, a, b)


def camada4_heliossincrona(html):
    """Camada 4 (707 a 744 km) com a inclinação heliossíncrona da sua altitude, em vez dos 97,2° da ordem da FCC:
    o plano mantém o horário local em vez de derivar. É como Boley, Lawler e Rein (2026) tratam essa camada."""
    return trocar(html, '{ lo: 707, hi: 744, inc: [97.2, 97.2], plane: "drift" }', '{ lo: 707, hi: 744, inc: [97.2, 97.2], plane: "sso" }')


def planos(html, modo):
    """Horário local dos planos das camadas 2, 4 e 6. "p10": dois planos por subcamada (06:00 e 18:00), nós em ±10° (referência);
    "ex": os mesmos planos com nós exatos; "dd": todos às 18:00 com dispersão gaussiana de 45 min; "all": todas as longitudes."""
    return trocar(html, PLANOS, 'const LTAN_PADRAO = "%s";' % modo)


def planos_dd(html, hora=18, sigma_min=45):
    """Todos os planos das camadas 2, 4 e 6 em torno de `hora`, com dispersão gaussiana de `sigma_min` minutos."""
    return trocar(planos(html, "dd"), DD, "ltan = %g + %.5f * Math.sqrt(" % (hora, sigma_min / 60.0))


def dispersao_p10(html, graus):
    """Dois planos por subcamada com os nós espalhados de modo uniforme em ±graus (a referência usa 10°)."""
    return trocar(html, "* (10 / 15) : 0);", "* (%g / 15) : 0);" % graus)


def sorteio_dos_planos(html, semente):
    """Outro sorteio do desvio do nó de cada plano (cenário de nós em ±10°). O sorteio dos satélites não muda."""
    return trocar(html, "const R = rng(20260529), v", "const R = rng(%d), v" % semente)


def divisao_igual(html):
    """Um terço dos satélites em cada faixa de altitude (1/6 por camada), em vez da proporção dos máximos da carta da SpaceX.
    Passa do máximo das camadas 1 e 2; era a premissa das versões anteriores do artigo."""
    return trocar(html, "const BLK_LIM = [0.166828, 0.579650];", "const BLK_LIM = [1 / 3, 2 / 3];")


def sombra_cilindrica(html):
    """Sombra da Terra sem atmosfera e com o Sol pontual: iluminado se o centro do Sol está acima do limbo geométrico."""
    a = "  float u = acos(clamp(-mu, -1.0, 1.0)) - asin(RG / r);"
    i = html.index(a)
    fim = html.index(chr(10), i)
    assert html.count(a) == 1
    return html[:fim] + chr(10) + "  return vec3(u >= 0.0 ? 1.0 : 0.0);" + html[fim:]


def limite_crumey(html, F, k_zenite=0.25):
    """Limite do olho pelo modelo de Crumey (2014) no lugar da relação de Schaefer (1990), na contagem de satélites
    e na de estrelas. Limiar de fonte pontual da Equação 34 de Crumey, com os coeficientes de Blackwell (Equação 28),
    que vale da visão escotópica à fotópica: dI = F (raiz(a1 B^1/2 + a2 B^3/4 + a3 B) + a4 B^1/4 + a5 B^1/2)^2, em lux,
    com B em cd/m2. Conversões do próprio artigo: mu = -2,5 log B + 12,58 e m = -2,5 log dI - 13,99.
    F é o fator de campo: Crumey indica de 1,4 a 2,4 para observadores reais e 2 como valor típico.
    O limiar de Crumey vale para a magnitude fora da atmosfera, e F já inclui a extinção no zênite; como aqui a magnitude
    do satélite já vem atenuada, soma-se ao limite a extinção no zênite (k_zenite, em magnitudes), para não contá-la duas vezes."""
    glsl = ("float Bc = pow(10.0, (12.58 - sb) / 2.5), q2 = sqrt(Bc), q4 = sqrt(q2);" + chr(10)
            + "    float rt = sqrt(max(5.949e-8 * q2 - 2.389e-7 * q2 * q4 + 2.459e-7 * Bc, 0.0)) + 4.120e-4 * q4 - 4.225e-4 * q2;" + chr(10)
            + "    float nelm = -2.5 * log10f(%.4f * rt * rt) - 13.99 + %.3f;" % (F, k_zenite))
    js = ("function nakedEyeLimit(sb) { const B = Math.pow(10, (12.58 - sb) / 2.5), q2 = Math.sqrt(B), q4 = Math.sqrt(q2), "
          "rt = Math.sqrt(Math.max(5.949e-8 * q2 - 2.389e-7 * q2 * q4 + 2.459e-7 * B, 0)) + 4.120e-4 * q4 - 4.225e-4 * q2; "
          "return -2.5 * Math.log10(%.4f * rt * rt) - 13.99 + %.3f; }" % (F, k_zenite))
    html = trocar(html, "float nelm = 7.93 - 5.0 * log10f(pow(10.0, 4.316 - sb / 5.0) + 1.0);", glsl)
    return trocar(html, "function nakedEyeLimit(sb) { return 7.93 - 5 * Math.log10(Math.pow(10, 4.316 - sb / 5) + 1); }", js)


def limite_hecht_por_crumey(html):
    """Equação 6 com a constante do fundo do céu como Crumey (2014, Equação 20) transcreve a fórmula de Hecht (1947):
    K = 1,259e3 por cd/m², pi vezes menor que a de Schaefer (1990, Equação 2: log K = -1,90 por nanolambert, 3,955e3 por cd/m²).
    No expoente, 4,316 passa a 4,316 - log10(pi)/2 = 4,0674. A constante da fonte (7,93) é a mesma nas duas."""
    html = trocar(html, "float nelm = 7.93 - 5.0 * log10f(pow(10.0, 4.316 - sb / 5.0) + 1.0);", "float nelm = 7.93 - 5.0 * log10f(pow(10.0, 4.0674 - sb / 5.0) + 1.0);")
    return trocar(html, "function nakedEyeLimit(sb) { return 7.93 - 5 * Math.log10(Math.pow(10, 4.316 - sb / 5) + 1); }",
                  "function nakedEyeLimit(sb) { return 7.93 - 5 * Math.log10(Math.pow(10, 4.0674 - sb / 5) + 1); }")


def direcoes_do_espalhamento_multiplo(html, lado):
    """Número de direções da integral do espalhamento múltiplo: lado × lado (o modelo usa 24 × 24 = 576)."""
    return trocar(html, "  const int SQ = 24;      // 576 direções", "  const int SQ = %d;      // direções" % lado)


def painel_translucido(html, tau):
    """Painel solar que deixa passar uma fração tau da luz do Sol, espalhada de forma difusa pelo verso.

    No modelo de referência, quem vê o satélite por trás (ângulo de fase maior que 90°) recebe do painel só a luz da Terra
    refletida pelo verso. Aqui o verso ganha a intensidade tau * A * |cos(fase)| / pi, de uma placa difusa em transmissão,
    com a luz do Sol incidindo pela normal. tau é uma premissa: a transmitância do painel do AI1 não é publicada."""
    return trocar(html, "  Isun = Idif + Ispec + Ibus;", "  Isun = Idif + Ispec + Ibus + %.5f * A_ARR * max(-nv, 0.0) / PI;" % tau)


def amanhecer_de_2038(html):
    """Troca a cena "2026, amanhecer" do roteiro por "2038, amanhecer" (500.000 satélites, Sol 14° abaixo do horizonte)."""
    return trocar(html, "    dawnShot(YEARS[0], 8, false, true),", "    dawnShot(YEARS[3], 8, false, true),")


def camada4_planos_inteiros(html, delta_h):
    """Camada 4 (707 a 744 km, 97,2°) em planos inteiros: dois planos por subcamada, como nas camadas 2 e 6, todos
    deslocados delta_h horas em relação ao terminador no instante da cena (nós às 18:00 + delta e às 06:00 + delta,
    com o desvio de ±10° de cada plano).

    No modelo de referência cada satélite dessa camada deriva desde a própria data de lançamento, o que espalha os nós
    por todos os horários. Um plano real tem um nó só e deriva inteiro (cerca de 3,1 h por ano); onde ele está numa
    data depende de quando foi criado, que não é publicado. Varrer delta de 0 a 12 h cobre todas as posições possíveis."""
    s = trocar(html, "      const tL = Math.min(launchMs(i), epochMs);          // ainda não lançado nesta data: entra como recém-lançado",
               '      const tL = sh.plane === "drift" ? epochMs : Math.min(launchMs(i), epochMs);')
    a = '        ltan = (lado ? 6 : 18) + (sat.ltanMode === "p10" ? PLANE_JIT[blk * 64 + sub * 2 + lado] * (10 / 15) : 0);'
    return trocar(s, a, a + ' if (sh.plane === "drift") ltan += %.3f;' % delta_h)


def satelite_v550(html, mag):
    """Satélite de brilho fixo, só corrigido pela distância: magnitude `mag` a 550 km, sem fase e sem luz da Terra.

    É o satélite de Hainaut (2026). A intensidade é I = d² · 10^(-0,4 (mag + 26,74)), com d = 550 km, em m².
    """
    i0 = (550e3) ** 2 * 10 ** (-0.4 * (mag + 26.74))
    return trocar(html, "  satPhot(r, -dir, Isun, Ies);", "  satPhot(r, -dir, Isun, Ies); Isun = %.6f; Ies = 0.0;" % i0)


def sem_lua(html):
    """Lua apagada (para comparar noites de datas diferentes sem o luar)."""
    return trocar(html, "  const rel = Math.pow(10, -0.4 * (mag + 26.74)) * (384400 / m.dist) ** 2;", "  const rel = 0;")


def mesmo_dia_do_ano(html):
    """As cenas de todos os anos passam para 7 de agosto, o dia da cena de 2040, em vez da lua nova de cada ano."""
    return trocar(html, "  const day = newMoonDay(Y.y);", "  const day = Date.UTC(Y.y, 7, 7, 18, 0, 0);")


def luz_espalhada_vezes(html, fator):
    """Luz dos satélites espalhada pela atmosfera multiplicada por um fator (mede o efeito de o módulo subestimá-la)."""
    a = "    L += E * (textureLod(uGlowR, uvt, 0.0).rgb * pR + textureLod(uGlowM, uvt, 0.0).rgb * pM + textureLod(uGlowMS, uvt, 0.0).rgb);"
    return trocar(html, a, a.replace("L += E *", "L += %.3f * E *" % fator))


def luz_espalhada_so_simples(html):
    """Luz espalhada dos satélites só com o espalhamento simples (sem o espalhamento múltiplo nem a luz refletida pelo solo)."""
    return trocar(html, " * pM + textureLod(uGlowMS, uvt, 0.0).rgb);", " * pM);")


def sensibilidade(html):
    """Testes de sensibilidade do artigo, uma premissa por vez: {premissa alterada: (texto da variante ou None, parâmetros de URL)}."""
    def t(a, b):
        return trocar(html, a, b)
    return {
        "Satélite tratado como esfera lambertiana de 160 m² (área vezes albedo)": (esfera160(html), ""),
        "Radiador 5° fora do alinhamento com o Sol": (radiador_desalinhado(html, 5), ""),
        "Radiador 3° fora do alinhamento com o Sol": (radiador_desalinhado(html, 3), ""),
        "Radiador 2° fora do alinhamento com o Sol": (radiador_desalinhado(html, 2), ""),
        "Radiador 1° fora do alinhamento com o Sol": (radiador_desalinhado(html, 1), ""),
        "Corpo 3 vezes mais refletivo (albedo 0,9)": (t("RHO_BUS: 0.3,", "RHO_BUS: 0.9,"), ""),
        "Limite do olho 0,5 magnitude mais fraco": (t("float nelm = 7.93 - 5.0", "float nelm = 8.43 - 5.0"), ""),
        "Painel com a normal 20° fora do Sol, para o nadir": (painel_fora20(html), ""),
        "Ar limpo": (None, "?ar=limpo"),
        "Albedo do painel 0,20 (4 vezes maior)": (t("RHO_ARR: 0.05,", "RHO_ARR: 0.20,"), ""),
        "Albedo do painel 0,10 (2 vezes maior)": (t("RHO_ARR: 0.05,", "RHO_ARR: 0.10,"), ""),
        "Dispersão do reflexo do vidro de 4°": (t("SPEC_M: 0.025,", "SPEC_M: 0.07,"), ""),
        "Albedo do verso do painel 0,001": (t("RHO_BACK: 0.2,", "RHO_BACK: 0.001,"), ""),
        "Albedo do verso do painel 0,4": (t("RHO_BACK: 0.2,", "RHO_BACK: 0.4,"), ""),
        "Albedo do radiador 0,2": (t("RHO_RAD: 0.8 }", "RHO_RAD: 0.2 }"), ""),
        "Albedo do painel 0,025 (metade)": (t("RHO_ARR: 0.05,", "RHO_ARR: 0.025,"), ""),
        "Limite do olho 0,5 magnitude mais brilhante": (t("float nelm = 7.93 - 5.0", "float nelm = 7.43 - 5.0"), ""),
        "Sem o corpo (só painel e radiador)": (t("A_BUS: 30.0,", "A_BUS: 0.0,"), ""),
        "Corpo como cubo de 4,5 m com uma face para o Sol": (corpo_cubo(html), ""),
    }
