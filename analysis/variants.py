"""Model variants, made by text replacement in Starmind.html (see common.trocar)."""
import math

from common import trocar

# shader line that returns the four sums of the count
CONTAGEM = "vCnt = vec4(1.0, lit ? 1.0 : 0.0, lit && sinEl > 0.5 ? 1.0 : 0.0, seen ? 1.0 : 0.0);"
RADIADOR = "  Ies += RHO_RAD * A_RAD * abs(dot(ya, v)) * radFactor(rs) * down / PI;"
PLANOS = 'const LTAN_PADRAO = "p10";'
DD = "ltan = 18 + 0.75 * Math.sqrt("


def por_magnitude(html):
    """The count returns the satellites with m < 3, 4, 5 and 6 (magnitude already with extinction), above the terrain."""
    return trocar(html, CONTAGEM, "vCnt = (mask > 0.5 ? 1.0 : 0.0) * vec4(m < 3.0 ? 1.0 : 0.0, m < 4.0 ? 1.0 : 0.0, m < 5.0 ? 1.0 : 0.0, m < 6.0 ? 1.0 : 0.0);")


def por_camada(html, sat_max=1000000):
    """The count returns the visible satellites per shell: 1+3+5 (randomly drawn planes), 2, 4 and 6.

    In genConstellation, shell = block * 2 + (i % 2), with the block given by satBlock (fractions BLK_LIM).
    """
    b0, b1 = round(0.166828 * sat_max), round(0.579650 * sat_max)
    assert "const BLK_LIM = [0.166828, 0.579650];" in html
    return trocar(html, CONTAGEM,
                  f"int blk = gl_VertexID < {b0} ? 0 : gl_VertexID < {b1} ? 1 : 2; bool odd = (gl_VertexID % 2) == 1; float sv = seen ? 1.0 : 0.0; "
                  "vCnt = sv * vec4(odd ? 0.0 : 1.0, (odd && blk == 0) ? 1.0 : 0.0, (odd && blk == 1) ? 1.0 : 0.0, (odd && blk == 2) ? 1.0 : 0.0);")


def esfera160(html):
    """Satellite as a 160 m² Lambertian sphere (area × albedo), without Earthshine: the model of Boley, Lawler and Rein (2026)."""
    fim = "      Ies += Fm * A_ARR * nv * EARTH_ALB * mus / PI;\n    }\n  }\n}"
    s = trocar(html, "  Isun = Idif + Ispec + Ibus;", "  Isun = 160.0 / PI * sphereLambert(nv);")
    return trocar(s, fim, fim[:-1] + "  Ies = 0.0;\n}")


def painel_fora20(html):
    """Panel normal 20° off the Sun, towards the nadir: the assumption of Jangid et al. (2026)."""
    s = trocar(html, "  vec3 n = uSun;                              // normal of the cell face\n  float nv = dot(n, v);                       // cosine of the phase angle",
               "  vec3 yq, zq; satFrame(r, yq, zq);\n  const float OFF = 0.3490659;\n  vec3 n = normalize(cos(OFF) * uSun - sin(OFF) * zq);   // normal 20° off the Sun, towards nadir\n  float nv = dot(n, v);                       // cosine of the viewing angle\n  float sv = dot(uSun, v);                    // cosine of the phase angle")
    s = trocar(s, "  float Idif = RHO_ARR * A_ARR * max(nv, 0.0) / PI;", "  float Idif = RHO_ARR * A_ARR * cos(OFF) * max(nv, 0.0) / PI;")
    s = trocar(s, "  float ch2 = max(0.5 * (1.0 + nv), 1e-4);    // cos² of the half-vector angle",
               "  float chh = max(dot(normalize(uSun + v), n), 0.0);\n  float ch2 = max(chh * chh, 1e-4);    // cos² of the angle between half-vector and normal")
    i0, i1 = s.index("void satPhot("), s.index("const VS_SAT")
    s = s[:i0] + trocar(s[i0:i1], "  float Fs = F0 + (1.0 - F0) * pow(1.0 - sqrt(ch2), 5.0);",
                        "  float Fs = F0 + (1.0 - F0) * pow(1.0 - sqrt(max(0.5 * (1.0 + sv), 0.0)), 5.0);") + s[i1:]
    return trocar(s, "  float Ibus = RHO_BUS * (A_BUS / PI) * sphereLambert(nv);", "  float Ibus = RHO_BUS * (A_BUS / PI) * sphereLambert(sv);")


def radiador_desalinhado(html, graus):
    """One face of the radiator receives the Sun at a grazing incidence of `graus`; half of the observers see it."""
    seno = "%.5f" % math.sin(math.radians(graus))
    return trocar(html, RADIADOR, RADIADOR + "\n  Isun += RHO_RAD * A_RAD * " + seno + " * max(dot(ya, v), 0.0) / PI;")


def corpo_cubo(html):
    """Body as a 4.5 m cube with one face towards the Sun (that of the geometric model), instead of a sphere of 30 m² cross-section.
    Only the face towards the Sun receives sunlight: an observer who sees the satellite from behind does not see the sunlit body.
    The sphere is equivalent to the same body in arbitrary orientation; the aligned cube is the extreme case. Earthshine is unchanged."""
    return trocar(html, "  float Ibus = RHO_BUS * (A_BUS / PI) * sphereLambert(nv);", "  float Ibus = RHO_BUS * (20.25 / PI) * max(nv, 0.0);")


def sem_via_lactea(html):
    """Sky background without the Milky Way (zodiacal light, airglow and diffuse starlight remain)."""
    return trocar(html, "    vec3 bg = milkyWay(d) + zodiacal(d, s) + md;", "    vec3 bg = zodiacal(d, s) + md;")


def fundo_mais_claro(html, delta_mag):
    """Sky background brighter only in the visibility criterion: delta_mag below 30° elevation,
    decreasing linearly to zero at the zenith. Measures the effect of an error in the sky background away from the zenith."""
    a = "    float sb = -2.5 * log10f(skyLum * 2.35e-11 / 1.8504) - 26.74;"
    b = "    sb -= %.3f * clamp((1.5707963 - asin(clamp(sinEl, 0.0, 1.0))) / 1.0471976, 0.0, 1.0);" % delta_mag
    return trocar(html, a, a + chr(10) + b)


def painel_laboratorio(html, modo):
    """Panel with the reflection curve measured in the laboratory on the Starlink v1.5 panel (Fankhauser, Tyson and Askari, 2023),
    instead of the diffuse plate with glass glint. On the AI1 the light is incident along the normal, and the curve depends only on the phase angle.

    mode "tabela": the curve measured at 5° incidence, per degree of offset from the specular direction (mean of both sides);
    mode "ajuste": the binomial fit of the authors, which they themselves say does not reproduce the specular peak.
    Earthshine on the cell face remains diffuse, with the equivalent albedo of the curve (0.009).
    """
    if modo == "tabela":
        import numpy as np
        from common import AQUI
        a = np.loadtxt(AQUI / "starlink" / "data" / "solar_array_brdf.csv", comments="#")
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
    """Each satellite with its own fixed pointing error, drawn from its index: two Gaussian angles with standard
    deviation sigma, one about the vertical axis (yaw) and the other about the wing axis (pitch).

    The panel normal no longer points exactly at the Sun. Yaw also takes the radiator out of alignment:
    the face that now sees the Sun receives the light at an incidence equal to the yaw angle (com_radiador=False turns this off).
    The 3D shape of the neighbors in the orbit view is not changed.
    """
    sig = "%.6f" % math.radians(sigma_graus)
    s = trocar(html, "void satPhot(vec3 r, vec3 v, out float Isun, out float Ies) {",
               "vec2 gPert = vec2(0.0);      // satellite pointing error (rad): yaw, pitch\nvoid satPhot(vec3 r, vec3 v, out float Isun, out float Ies) {")
    s = trocar(s, "  satPhot(r, -dir, Isun, Ies);",
               "  {\n    uint hs = uint(gl_VertexID) * 747796405u + 2891336453u;\n"
               "    hs = ((hs >> ((hs >> 28u) + 4u)) ^ hs) * 277803737u; hs = (hs >> 22u) ^ hs;\n"
               "    float u1 = (float(hs & 0xFFFFu) + 0.5) / 65536.0, u2 = float(hs >> 16u) / 65536.0;\n"
               "    gPert = " + sig + " * sqrt(-2.0 * log(u1)) * vec2(cos(6.2831853 * u2), sin(6.2831853 * u2));\n  }\n"
               "  satPhot(r, -dir, Isun, Ies);")
    s = trocar(s, "  vec3 n = uSun;                              // normal of the cell face\n  float nv = dot(n, v);                       // cosine of the phase angle",
               "  vec3 yq, zq; satFrame(r, yq, zq);\n  vec3 n = normalize(uSun + tan(gPert.x) * yq + tan(gPert.y) * zq);   // normal with the pointing error\n"
               "  float nv = dot(n, v);                       // cosine of the viewing angle\n  float sv = dot(uSun, v);                    // cosine of the phase angle\n"
               "  float ns = dot(n, uSun);                    // cosine of the Sun's incidence")
    s = trocar(s, "  float Idif = RHO_ARR * A_ARR * max(nv, 0.0) / PI;", "  float Idif = RHO_ARR * A_ARR * ns * max(nv, 0.0) / PI;")
    s = trocar(s, "  float ch2 = max(0.5 * (1.0 + nv), 1e-4);    // cos² of the half-vector angle",
               "  float chh = max(dot(normalize(uSun + v), n), 0.0);\n  float ch2 = max(chh * chh, 1e-4);    // cos² of the angle between half-vector and normal")
    i0, i1 = s.index("void satPhot("), s.index("const VS_SAT")
    s = s[:i0] + trocar(s[i0:i1], "  float Fs = F0 + (1.0 - F0) * pow(1.0 - sqrt(ch2), 5.0);",
                        "  float Fs = F0 + (1.0 - F0) * pow(1.0 - sqrt(max(0.5 * (1.0 + sv), 0.0)), 5.0);") + s[i1:]
    s = trocar(s, "  float Ibus = RHO_BUS * (A_BUS / PI) * sphereLambert(nv);", "  float Ibus = RHO_BUS * (A_BUS / PI) * sphereLambert(sv);")
    if com_radiador:
        s = trocar(s, "  Isun = Idif + Ispec + Ibus;",
                   "  Isun = Idif + Ispec + Ibus;\n"
                   "  {   // radiator misaligned: the sunward face receives light at an incidence equal to the yaw\n"
                   "    vec3 yr = normalize(cos(gPert.x) * yq - sin(gPert.x) * uSun);\n    float sr = dot(yr, uSun);\n    vec3 nl = sr > 0.0 ? yr : -yr;\n"
                   "    Isun += RHO_RAD * A_RAD * abs(sr) * max(dot(nl, v), 0.0) / PI;\n  }")
    return s


def extincao_kasten_young(html, k):
    """In the count by magnitude, replaces the extinction of the simulation with k magnitudes per airmass,
    with the airmass of Kasten and Young (1989), as in Boley, Lawler and Rein (2026), who use k = 0.15."""
    a = "    float m = -26.74 - 2.5 * log10f(max(dot(E, LUMW), 1e-30) / 1.8504);"
    b = ("    vec3 E0 = uEsun * (Ts * Isun + Ies) * uMitig / (dm * dm);      // without the simulation's extinction" + chr(10)
         + "    float eld = degrees(asin(clamp(sinEl, 0.0, 1.0)));" + chr(10)
         + "    float m = -26.74 - 2.5 * log10f(max(dot(E0, LUMW), 1e-30) / 1.8504) + %.3f / (sinEl + 0.50572 * pow(eld + 6.07995, -1.6364));" % k)
    return trocar(html, a, b)


def camada4_heliossincrona(html):
    """Shell 4 (707 to 744 km) with the sun-synchronous inclination for its altitude, instead of the 97.2° of the FCC order:
    the plane keeps its local time instead of drifting. This is how Boley, Lawler and Rein (2026) treat this shell."""
    return trocar(html, '{ lo: 707, hi: 744, inc: [97.2, 97.2], plane: "drift" }', '{ lo: 707, hi: 744, inc: [97.2, 97.2], plane: "sso" }')


def planos(html, modo):
    """Local time of the planes of shells 2, 4 and 6. "p10": two planes per subshell (06:00 and 18:00), nodes within ±10° (reference);
    "ex": the same planes with exact nodes; "dd": all at 18:00 with a Gaussian spread of 45 min; "all": all longitudes."""
    return trocar(html, PLANOS, 'const LTAN_PADRAO = "%s";' % modo)


def planos_dd(html, hora=18, sigma_min=45):
    """All planes of shells 2, 4 and 6 around `hora`, with a Gaussian spread of `sigma_min` minutes."""
    return trocar(planos(html, "dd"), DD, "ltan = %g + %.5f * Math.sqrt(" % (hora, sigma_min / 60.0))


def dispersao_p10(html, graus):
    """Two planes per subshell with the nodes spread uniformly within ±graus (the reference uses 10°)."""
    return trocar(html, "* (10 / 15) : 0);", "* (%g / 15) : 0);" % graus)


def sorteio_dos_planos(html, semente):
    """Another random draw of the node offset of each plane (nodes-within-±10° scenario). The draw of the satellites does not change."""
    return trocar(html, "const R = rng(20260529), v", "const R = rng(%d), v" % semente)


def divisao_igual(html):
    """One third of the satellites in each altitude band (1/6 per shell), instead of the proportion of the maxima in the SpaceX letter.
    It exceeds the maximum of shells 1 and 2; it was the assumption of earlier versions of the paper."""
    return trocar(html, "const BLK_LIM = [0.166828, 0.579650];", "const BLK_LIM = [1 / 3, 2 / 3];")


def sombra_cilindrica(html):
    """Shadow of the Earth without atmosphere and with a point Sun: sunlit if the center of the Sun is above the geometric limb."""
    a = "  float u = acos(clamp(-mu, -1.0, 1.0)) - asin(RG / r);"
    i = html.index(a)
    fim = html.index(chr(10), i)
    assert html.count(a) == 1
    return html[:fim] + chr(10) + "  return vec3(u >= 0.0 ? 1.0 : 0.0);" + html[fim:]


def limite_crumey(html, F, k_zenite=0.25):
    """Naked-eye limit from the Crumey (2014) model instead of the Schaefer (1990) relation, in the satellite count
    and in the star count. Point-source threshold from Equation 34 of Crumey, with the Blackwell coefficients (Equation 28),
    valid from scotopic to photopic vision: dI = F (sqrt(a1 B^1/2 + a2 B^3/4 + a3 B) + a4 B^1/4 + a5 B^1/2)^2, in lux,
    with B in cd/m2. Conversions from that paper: mu = -2.5 log B + 12.58 and m = -2.5 log dI - 13.99.
    F is the field factor: Crumey gives 1.4 to 2.4 for real observers and 2 as a typical value.
    The Crumey threshold applies to the magnitude outside the atmosphere, and F already includes the zenith extinction; since here the satellite
    magnitude is already attenuated, the zenith extinction (k_zenite, in magnitudes) is added to the limit, so that it is not counted twice."""
    glsl = ("float Bc = pow(10.0, (12.58 - sb) / 2.5), q2 = sqrt(Bc), q4 = sqrt(q2);" + chr(10)
            + "    float rt = sqrt(max(5.949e-8 * q2 - 2.389e-7 * q2 * q4 + 2.459e-7 * Bc, 0.0)) + 4.120e-4 * q4 - 4.225e-4 * q2;" + chr(10)
            + "    float nelm = -2.5 * log10f(%.4f * rt * rt) - 13.99 + %.3f;" % (F, k_zenite))
    js = ("function nakedEyeLimit(sb) { const B = Math.pow(10, (12.58 - sb) / 2.5), q2 = Math.sqrt(B), q4 = Math.sqrt(q2), "
          "rt = Math.sqrt(Math.max(5.949e-8 * q2 - 2.389e-7 * q2 * q4 + 2.459e-7 * B, 0)) + 4.120e-4 * q4 - 4.225e-4 * q2; "
          "return -2.5 * Math.log10(%.4f * rt * rt) - 13.99 + %.3f; }" % (F, k_zenite))
    html = trocar(html, "float nelm = 7.93 - 5.0 * log10f(pow(10.0, 4.316 - sb / 5.0) + 1.0);", glsl)
    return trocar(html, "function nakedEyeLimit(sb) { return 7.93 - 5 * Math.log10(Math.pow(10, 4.316 - sb / 5) + 1); }", js)


def limite_hecht_por_crumey(html):
    """Equation 6 with the sky-background constant as Crumey (2014, Equation 20) transcribes the Hecht (1947) formula:
    K = 1.259e3 per cd/m², pi times smaller than that of Schaefer (1990, Equation 2: log K = -1.90 per nanolambert, 3.955e3 per cd/m²).
    In the exponent, 4.316 becomes 4.316 - log10(pi)/2 = 4.0674. The source constant (7.93) is the same in both."""
    html = trocar(html, "float nelm = 7.93 - 5.0 * log10f(pow(10.0, 4.316 - sb / 5.0) + 1.0);", "float nelm = 7.93 - 5.0 * log10f(pow(10.0, 4.0674 - sb / 5.0) + 1.0);")
    return trocar(html, "function nakedEyeLimit(sb) { return 7.93 - 5 * Math.log10(Math.pow(10, 4.316 - sb / 5) + 1); }",
                  "function nakedEyeLimit(sb) { return 7.93 - 5 * Math.log10(Math.pow(10, 4.0674 - sb / 5) + 1); }")


def direcoes_do_espalhamento_multiplo(html, lado):
    """Number of directions in the multiple-scattering integral: lado × lado (the model uses 24 × 24 = 576)."""
    return trocar(html, "  const int SQ = 24;      // 576 directions", "  const int SQ = %d;      // direções" % lado)


def painel_translucido(html, tau):
    """Solar panel that transmits a fraction tau of the sunlight, scattered diffusely by the back side.

    In the reference model, an observer who sees the satellite from behind (phase angle greater than 90°) receives from the panel only
    the Earthshine reflected by the back side. Here the back side gains the intensity tau * A * |cos(phase)| / pi, of a diffuse plate in transmission,
    with the sunlight incident along the normal. tau is an assumption: the transmittance of the AI1 panel is not published."""
    return trocar(html, "  Isun = Idif + Ispec + Ibus;", "  Isun = Idif + Ispec + Ibus + %.5f * A_ARR * max(-nv, 0.0) / PI;" % tau)


def amanhecer_de_2038(html):
    """Replaces the "2026, amanhecer" (2026, dawn) scene of the timeline with "2038, amanhecer" (500,000 satellites, Sun 14° below the horizon)."""
    return trocar(html, "    dawnShot(YEARS[0], 8, false, true),", "    dawnShot(YEARS[3], 8, false, true),")


def camada4_planos_inteiros(html, delta_h):
    """Shell 4 (707 to 744 km, 97.2°) as whole planes: two planes per subshell, as in shells 2 and 6, all
    shifted by delta_h hours relative to the terminator at the instant of the scene (nodes at 18:00 + delta and at 06:00 + delta,
    with the ±10° offset of each plane).

    In the reference model each satellite of this shell drifts from its own launch date, which spreads the nodes
    over all local times. A real plane has a single node and drifts as a whole (about 3.1 h per year); where it is on a given
    date depends on when it was created, which is not published. Sweeping delta from 0 to 12 h covers all possible positions."""
    s = trocar(html, "      const tL = Math.min(launchMs(i), epochMs);          // not yet launched at this date: enters as newly launched",
               '      const tL = sh.plane === "drift" ? epochMs : Math.min(launchMs(i), epochMs);')
    a = '        ltan = (lado ? 6 : 18) + (sat.ltanMode === "p10" ? PLANE_JIT[blk * 64 + sub * 2 + lado] * (10 / 15) : 0);'
    return trocar(s, a, a + ' if (sh.plane === "drift") ltan += %.3f;' % delta_h)


def satelite_v550(html, mag):
    """Satellite of fixed brightness, corrected only for distance: magnitude `mag` at 550 km, no phase dependence and no Earthshine.

    This is the satellite of Hainaut (2026). The intensity is I = d² · 10^(-0.4 (mag + 26.74)), with d = 550 km, in m².
    """
    i0 = (550e3) ** 2 * 10 ** (-0.4 * (mag + 26.74))
    return trocar(html, "  satPhot(r, -dir, Isun, Ies);", "  satPhot(r, -dir, Isun, Ies); Isun = %.6f; Ies = 0.0;" % i0)


def sem_lua(html):
    """Moon switched off (to compare nights on different dates without moonlight)."""
    return trocar(html, "  const rel = Math.pow(10, -0.4 * (mag + 26.74)) * (384400 / m.dist) ** 2;", "  const rel = 0;")


def mesmo_dia_do_ano(html):
    """The scenes of all years move to 7 August, the day of the 2040 scene, instead of the new moon of each year."""
    return trocar(html, "  const day = newMoonDay(Y.y);", "  const day = Date.UTC(Y.y, 7, 7, 18, 0, 0);")


def luz_espalhada_vezes(html, fator):
    """Satellite light scattered by the atmosphere multiplied by a factor (measures the effect of the module underestimating it)."""
    a = "    L += E * (textureLod(uGlowR, uvt, 0.0).rgb * pR + textureLod(uGlowM, uvt, 0.0).rgb * pM + textureLod(uGlowMS, uvt, 0.0).rgb);"
    return trocar(html, a, a.replace("L += E *", "L += %.3f * E *" % fator))


def luz_espalhada_so_simples(html):
    """Satellite scattered light with single scattering only (without multiple scattering or the light reflected by the ground)."""
    return trocar(html, " * pM + textureLod(uGlowMS, uvt, 0.0).rgb);", " * pM);")


def sensibilidade(html):
    """Sensitivity tests of the paper, one assumption at a time: {changed assumption: (variant text or None, URL parameters)}."""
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
