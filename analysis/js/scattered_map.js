// Satellite light at the 2040 dusk at the Chapada, at two instants (Sun at −14°, the scene of the paper, and Sun at −21°,
// the condition of Hainaut, 2026): the map of direct light per sky cell (input of the scattering module), the scattered
// light that the module computes, the natural sky and the count by fixed magnitude cut.
// The Python script applies to the same map the formula of Krisciunas and Schaefer (1991), the method of Hainaut.
(() => {
  mode = "ground"; obsLat = SITE.lat * D2R; obsLon = SITE.lon * D2R; obsH = SITE.h; terrStyle = SITE.style;
  sat.ltanMode = LTAN_PADRAO;
  const S10 = 1.225e-11;
  const lum = (p, k) => 0.2126 * p[k] + 0.7152 * p[k + 1] + 0.0722 * p[k + 2];
  // count: sunlit; magnitude < 7 without extinction; magnitude < 7 with extinction; visible by the criterion of the paper
  const alvo = "vCnt = vec4(1.0, lit ? 1.0 : 0.0, lit && sinEl > 0.5 ? 1.0 : 0.0, seen ? 1.0 : 0.0);";
  if (!VS_SAT.includes(alvo)) return JSON.stringify("âncora não encontrada");
  const P2 = program(FS_CNT, VS_SAT.replace(alvo,
    "float m0 = -26.74 - 2.5 * log10f(max(dot(uEsun * (Ts * Isun + Ies) * uMitig / (dm * dm), LUMW), 1e-30) / 1.8504);" +
    " vCnt = vec4(lit ? 1.0 : 0.0, m0 < 7.0 ? 1.0 : 0.0, m < 7.0 ? 1.0 : 0.0, seen ? 1.0 : 0.0);"), "aOrb");
  const px = new Float32Array(PROBE_N * PROBE_N * 4), gpx = new Float32Array(48 * 48 * 4), mpx = new Float32Array(256 * 256 * 4);
  const lerSonda = (el, az) => {
    const fr = (90 - el) / 90, a = az * D2R;
    const x = Math.round((0.5 - 0.5 * fr * Math.sin(a)) * PROBE_N - 0.5), y = Math.round((0.5 + 0.5 * fr * Math.cos(a)) * PROBE_N - 0.5);
    let L = 0;
    for (let j = -1; j <= 1; j++) for (let i = -1; i <= 1; i++) L += lum(px, ((y + j) * PROBE_N + x + i) * 4);
    return L / 9 / S10;
  };
  const lerModulo = (el, az) => {
    const fr = (90 - el) / 90, a = az * D2R;
    const u = (0.5 - 0.5 * fr * Math.sin(a)) * 48 - 0.5, v = (0.5 + 0.5 * fr * Math.cos(a)) * 48 - 0.5;
    const x0 = Math.max(0, Math.min(46, Math.floor(u))), y0 = Math.max(0, Math.min(46, Math.floor(v))), fx = u - x0, fy = v - y0;
    const g = (x, y) => lum(gpx, (y * 48 + x) * 4);
    return ((1 - fx) * (1 - fy) * g(x0, y0) + fx * (1 - fy) * g(x0 + 1, y0) + (1 - fx) * fy * g(x0, y0 + 1) + fx * fy * g(x0 + 1, y0 + 1)) / S10;
  };
  const Y = YEARS.find(y => y.y === 2040);
  const instantes = [["Sol a −14° (cena de 2040)", Y.t0], ["Sol a −21°", findSunset(SITE.lat, SITE.lon, Y.t0 - 3 * 3600e3, -21)]];
  const out = [];
  for (const [nome, ms] of instantes) {
    constAt(ms);
    const F0 = frameState(ms, true);
    const azSol = (Math.atan2(v3.dot(F0.sun, F0.east), v3.dot(F0.sun, F0.north)) / D2R + 360) % 360;
    const dirs = [["zênite", 90, 0], ["30° no azimute do Sol", 30, azSol], ["30° no azimute oposto ao Sol", 30, (azSol + 180) % 360], ["60° no azimute oposto ao Sol", 60, (azSol + 180) % 360]];
    // natural sky, without the satellites
    ui.layers.value = "0"; glow.key = ""; renderProbe(ms);
    gl.bindFramebuffer(gl.FRAMEBUFFER, probe.fb); gl.readBuffer(gl.COLOR_ATTACHMENT0); gl.readPixels(0, 0, PROBE_N, PROBE_N, gl.RGBA, gl.FLOAT, px);
    const natural = dirs.map(d => lerSonda(d[1], d[2]));
    // with the satellites: the module redoes the map and the scattered light
    ui.layers.value = "2000"; glow.key = "";
    const F = renderProbe(ms);
    gl.bindFramebuffer(gl.FRAMEBUFFER, probe.fb); gl.readBuffer(gl.COLOR_ATTACHMENT0); gl.readPixels(0, 0, PROBE_N, PROBE_N, gl.RGBA, gl.FLOAT, px);
    const com = dirs.map(d => lerSonda(d[1], d[2]));
    gl.bindFramebuffer(gl.FRAMEBUFFER, satGlow.fb); gl.readBuffer(gl.COLOR_ATTACHMENT0); gl.readPixels(0, 0, 48, 48, gl.RGBA, gl.FLOAT, gpx);
    const modulo = dirs.map(d => lerModulo(d[1], d[2]));
    gl.bindFramebuffer(gl.FRAMEBUFFER, satMap.fb); gl.readBuffer(gl.COLOR_ATTACHMENT0); gl.readPixels(0, 0, 256, 256, gl.RGBA, gl.FLOAT, mpx);
    // sum per cell of 8 × 8 pixels: irradiance of the satellites before extinction, weighted as luminance, in units of the Sun in V
    const mapa = [];
    for (let cy = 0; cy < 32; cy++) for (let cx = 0; cx < 32; cx++) {
      let s = 0;
      for (let j = 0; j < 8; j++) for (let i = 0; i < 8; i++) s += lum(mpx, ((cy * 8 + j) * 256 + cx * 8 + i) * 4);
      mapa.push(+(s * 1e-12 / 1.8504).toExponential(4));
    }
    // count
    gl.useProgram(P2.p); bindLUTs(P2);
    const S = P2.u;
    satUniforms(S, F);
    gl.uniform3fv(S.uCam, F.camPos); gl.uniform1f(S.uT, (ms - sat.epochMs) / 1000); gl.uniform1f(S.uMaxAlt, 2000); gl.uniform1f(S.uCount, 1);
    gl.uniform3fv(S.uObsE, F.east); gl.uniform3fv(S.uObsN, F.north); gl.uniform3fv(S.uObsU, F.upG);
    gl.activeTexture(gl.TEXTURE11); gl.bindTexture(gl.TEXTURE_2D, probe.tex); gl.uniform1i(S.uProbe, 11);
    gl.activeTexture(gl.TEXTURE12); gl.bindTexture(gl.TEXTURE_2D, probe.meter.tex); gl.uniform1i(S.uProbeMask, 12);
    gl.uniform1f(S.uPass, 0);
    gl.bindVertexArray(satVAO); gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE); gl.blendEquation(gl.FUNC_ADD);
    gl.viewport(0, 0, CNT_N, CNT_N);
    gl.bindFramebuffer(gl.FRAMEBUFFER, cntSum.fb); gl.drawBuffers([gl.COLOR_ATTACHMENT0]); gl.clearBufferfv(gl.COLOR, 0, [0, 0, 0, 0]);
    gl.drawArrays(gl.POINTS, 0, SAT_MAX);
    gl.readBuffer(gl.COLOR_ATTACHMENT0); gl.readPixels(0, 0, CNT_N, CNT_N, gl.RGBA, gl.FLOAT, cntBuf);
    const n = [0, 0, 0, 0];
    for (let q = 0; q < cntBuf.length; q += 4) for (let c = 0; c < 4; c++) n[c] += cntBuf[q + c];
    gl.disable(gl.BLEND); gl.bindVertexArray(null); gl.bindBuffer(gl.ARRAY_BUFFER, quad);
    const A = useAtmosphere(true);
    out.push({ instante: nome, ms, sol: +sunElevAt(ms, SITE.lat, SITE.lon).toFixed(2), az_sol: +azSol.toFixed(1), tauE: Array.from(A.tau.E),
      iluminados: Math.round(n[0]), mag7_sem_extincao: Math.round(n[1]), mag7_com_extincao: Math.round(n[2]), visiveis: Math.round(n[3]),
      direcoes: dirs.map((d, i) => ({ nome: d[0], el: d[1], az: +d[2].toFixed(1), natural_S10: +natural[i].toFixed(1), com_satelites_S10: +com[i].toFixed(1), espalhada_S10: +modulo[i].toFixed(2) })),
      mapa });
  }
  ui.layers.value = "2000"; glow.key = "";
  return JSON.stringify(out);
})()
