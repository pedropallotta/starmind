// Summed direct light of all satellites, by elevation band, compared with the natural sky (in S10),
// and the part that comes from satellites too faint for the eye.
(() => {
  // Summed light of the satellites, by elevation band, compared with the natural sky brightness (in S10)
  mode = "ground"; obsLat = SITE.lat * D2R; obsLon = SITE.lon * D2R; obsH = SITE.h; terrStyle = SITE.style;
  ui.layers.value = "2000"; sat.ltanMode = LTAN_PADRAO;
  let vs = VS_SAT.replace("uniform float uCount;", "uniform float uCount; uniform vec2 uBand;");
  const alvo = "vCnt = vec4(1.0, lit ? 1.0 : 0.0, lit && sinEl > 0.5 ? 1.0 : 0.0, seen ? 1.0 : 0.0);";
  if (!vs.includes(alvo)) return "âncora não encontrada";
  vs = vs.replace(alvo, "float inb = (sinEl >= uBand.x && sinEl < uBand.y && mask > 0.5) ? 1.0 : 0.0; float fl = dot(E, LUMW) * 1e13; vCnt = vec4(inb, inb * fl, inb * (seen ? 0.0 : fl), inb * (seen ? 1.0 : 0.0));");
  const P2 = program(FS_CNT, vs, "aOrb");
  const S10 = 1.225e-11, out = [];
  const bandas = [[5, 10], [10, 20], [20, 30], [30, 60], [60, 90]];
  function medir(nome, ms, mitig) {
    const keep = satMitig; satMitig = mitig;
    constAt(ms);
    const F = renderProbe(ms);
    // natural sky per band (mean weighted by the solid angle of the equidistant probe)
    const px = new Float32Array(PROBE_N * PROBE_N * 4);
    gl.bindFramebuffer(gl.FRAMEBUFFER, probe.fb); gl.readBuffer(gl.COLOR_ATTACHMENT0);
    gl.readPixels(0, 0, PROBE_N, PROBE_N, gl.RGBA, gl.FLOAT, px);
    const nat = bandas.map(() => [0, 0]);
    for (let y = 0; y < PROBE_N; y++) for (let x = 0; x < PROBE_N; x++) {
      const dx = (x + 0.5) / PROBE_N * 2 - 1, dy = (y + 0.5) / PROBE_N * 2 - 1, fr = Math.hypot(dx, dy);
      if (fr >= 1) continue;
      const th = fr * Math.PI / 2, el = 90 - fr * 90, w = fr > 1e-6 ? Math.sin(th) / th : 1, k = (y * PROBE_N + x) * 4;
      const L = 0.2126 * px[k] + 0.7152 * px[k + 1] + 0.0722 * px[k + 2];
      bandas.forEach(([a, b], i) => { if (el >= a && el < b) { nat[i][0] += L * w; nat[i][1] += w; } });
    }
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
    const linhas = [];
    bandas.forEach(([a, b], i) => {
      gl.bindFramebuffer(gl.FRAMEBUFFER, cntSum.fb); gl.drawBuffers([gl.COLOR_ATTACHMENT0]); gl.clearBufferfv(gl.COLOR, 0, [0, 0, 0, 0]);
      gl.uniform2f(S.uBand, Math.sin(a * D2R), Math.sin(b * D2R));
      gl.drawArrays(gl.POINTS, 0, SAT_MAX);
      gl.readBuffer(gl.COLOR_ATTACHMENT0); gl.readPixels(0, 0, CNT_N, CNT_N, gl.RGBA, gl.FLOAT, cntBuf);
      let n = 0, fAll = 0, fFaint = 0, seen = 0;
      for (let q = 0; q < cntBuf.length; q += 4) { n += cntBuf[q]; fAll += cntBuf[q + 1]; fFaint += cntBuf[q + 2]; seen += cntBuf[q + 3]; }
      const omega = 2 * Math.PI * (Math.sin(b * D2R) - Math.sin(a * D2R)), natural = nat[i][0] / nat[i][1] / S10;
      const fracos = fFaint * 1e-13 / omega / S10, todos = fAll * 1e-13 / omega / S10;
      linhas.push({ elevacao: a + "-" + b + "°", satelites: n, visiveis: seen, ceuNatural_S10: Math.round(natural), satelitesInvisiveis_S10: Math.round(fracos), todosOsSatelites_S10: Math.round(todos),
        aumentoDoFundo_mag: +(2.5 * Math.log10(1 + fracos / natural)).toFixed(2) });
    });
    gl.disable(gl.BLEND); gl.bindVertexArray(null); gl.bindBuffer(gl.ARRAY_BUFFER, quad);
    satMitig = keep;
    out.push({ quando: nome, faixas: linhas });
  }
  const Y = YEARS.find(y => y.y === 2040), sunset = findSunset(SITE.lat, SITE.lon, Y.t0 - 3 * 3600e3, -0.833);
  medir("2040, anoitecer (Sol a -14°)", Y.t0, 1);
  medir("2040, 2 h após o pôr do sol", sunset + 2 * 3600e3, 1);
  return JSON.stringify(out);
})()
