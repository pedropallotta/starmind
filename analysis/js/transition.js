// Satellites in the transition band of the shadow of the Earth (between 0.1% and 99.9% of the sunlight, in green),
// in the 2040 scene, 2 h and 4.1 h after sunset. Also checks the shadow table of the shader against the CPU.
(() => {
  mode = "ground"; obsLat = SITE.lat * D2R; obsLon = SITE.lon * D2R; obsH = SITE.h; terrStyle = SITE.style;
  ui.layers.value = "2000"; sat.ltanMode = LTAN_PADRAO;
  const p = [0, 0, 0];
  // the same lookup as in the shader, on the CPU: bilinear interpolation of the table
  function tabela(r, mu) {
    const u = Math.acos(Math.max(-1, Math.min(1, -mu))) - Math.asin(RG / r), x = (u - SH.U0) / (SH.U1 - SH.U0);
    if (x >= 1) return [1, 1, 1]; if (x <= 0) return [0, 0, 0];
    const fx = x * (SH.NU - 1), fy = Math.max(0, Math.min(1, (r - RG - ES.ALT0) / (ES.ALT1 - ES.ALT0))) * (ES.NALT - 1);
    const i = Math.min(SH.NU - 2, Math.floor(fx)), j = Math.min(ES.NALT - 2, Math.floor(fy)), a = fx - i, b = fy - j, D = tShadow.data;
    return [0, 1, 2].map(c => (D[(j * SH.NU + i) * 4 + c] * (1 - a) + D[(j * SH.NU + i + 1) * 4 + c] * a) * (1 - b) + (D[((j + 1) * SH.NU + i) * 4 + c] * (1 - a) + D[((j + 1) * SH.NU + i + 1) * 4 + c] * a) * b);
  }
  const Y = YEARS.find(y => y.y === 2040), sunset = findSunset(SITE.lat, SITE.lon, Y.t0 - 3 * 3600e3, -0.833), out = [];
  for (const [nome, ms] of [["cena de 2040", Y.t0], ["2 h", sunset + 2 * 3600e3], ["4,1 h", sunset + 4.1 * 3600e3]]) {
    constAt(ms);
    const jd = julian(ms), sun = sunECI(jd).dir, th0 = gmst(jd), c = Math.cos(th0), s = Math.sin(th0);
    const ux = Math.cos(obsLat) * Math.cos(obsLon), uy = Math.cos(obsLat) * Math.sin(obsLon), uz = Math.sin(obsLat);
    const up = [c * ux - s * uy, s * ux + c * uy, uz], obs = v3.mul(up, RG + obsH);
    let lit1 = 0, meia = 0, verdeSoma = 0, geo = 0, faixa = 0;
    for (let i = 0; i < SAT_MAX; i++) {
      const a = satPosECI(i, ms, p);
      const rx = p[0] - obs[0], ry = p[1] - obs[1], rz = p[2] - obs[2];
      if (rx * up[0] + ry * up[1] + rz * up[2] <= 0) continue;
      const mu = (p[0] * sun[0] + p[1] * sun[1] + p[2] * sun[2]) / a, T = tabela(a, mu);
      if (Math.max(T[0], T[1], T[2]) > 0.01) lit1++;
      if (T[1] > 0.5) meia++;
      verdeSoma += T[1];
      const u = Math.acos(-mu) - Math.asin(RG / a);
      if (u > 0) geo++;
      if (T[1] > 0.001 && T[1] < 0.999) faixa++;
    }
    const g = countSats(ms, SAT_MAX, 2000);
    out.push({ quando: nome, shader_iluminados: g.above, cpu_iluminados_1pct: lit1, cpu_verdeAcimaDe50pct: meia, cpu_somaLuzVerde: Math.round(verdeSoma), cilindro: geo, naFaixaDeTransicao: faixa });
  }
  return JSON.stringify(out);
})()
