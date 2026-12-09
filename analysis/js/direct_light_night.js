// Over the 2040 dusk at the Chapada: the summed direct light of all satellites, spread over the sky
// (the quantity of Jangid et al., 2026), and the light that the satellites scatter in the atmosphere (that of the paper), in S10,
// alongside the natural sky without satellites.
(() => {
  mode = "ground"; obsLat = SITE.lat * D2R; obsLon = SITE.lon * D2R; obsH = SITE.h; terrStyle = SITE.style;
  sat.ltanMode = LTAN_PADRAO;
  let vs = VS_SAT.replace("uniform float uCount;", "uniform float uCount; uniform vec2 uBand;");
  const alvo = "vCnt = vec4(1.0, lit ? 1.0 : 0.0, lit && sinEl > 0.5 ? 1.0 : 0.0, seen ? 1.0 : 0.0);";
  if (!vs.includes(alvo)) return JSON.stringify("âncora não encontrada");
  vs = vs.replace(alvo, "float inb = (sinEl >= uBand.x && sinEl < uBand.y && mask > 0.5) ? 1.0 : 0.0; float fl = dot(E, LUMW) * 1e13; vCnt = vec4(inb, inb * fl, inb * (lit ? 1.0 : 0.0), inb * (seen ? 1.0 : 0.0));");
  const P2 = program(FS_CNT, vs, "aOrb");
  const S10 = 1.225e-11, px = new Float32Array(PROBE_N * PROBE_N * 4);
  const cortes = [0, 20];
  function sonda(ms, camadas) {
    ui.layers.value = camadas; glow.key = "";
    const F = renderProbe(ms);
    gl.bindFramebuffer(gl.FRAMEBUFFER, probe.fb); gl.readBuffer(gl.COLOR_ATTACHMENT0);
    gl.readPixels(0, 0, PROBE_N, PROBE_N, gl.RGBA, gl.FLOAT, px);
    const m = cortes.map(() => [0, 0]);
    for (let y = 0; y < PROBE_N; y++) for (let x = 0; x < PROBE_N; x++) {
      const dx = (x + 0.5) / PROBE_N * 2 - 1, dy = (y + 0.5) / PROBE_N * 2 - 1, fr = Math.hypot(dx, dy);
      if (fr >= 1) continue;
      const th = fr * Math.PI / 2, el = 90 - fr * 90, w = fr > 1e-6 ? Math.sin(th) / th : 1, k = (y * PROBE_N + x) * 4;
      const L = 0.2126 * px[k] + 0.7152 * px[k + 1] + 0.0722 * px[k + 2];
      cortes.forEach((a, i) => { if (el >= a) { m[i][0] += L * w; m[i][1] += w; } });
    }
    const c = (Math.floor(PROBE_N / 2) * PROBE_N + Math.floor(PROBE_N / 2)) * 4;
    return { F, zenite: (0.2126 * px[c] + 0.7152 * px[c + 1] + 0.0722 * px[c + 2]) / S10, media: m.map(v => v[0] / v[1] / S10) };
  }
  const Y = YEARS.find(y => y.y === 2040), sunset = findSunset(SITE.lat, SITE.lon, Y.t0 - 3 * 3600e3, -0.833), out = [];
  const minutos = [20, 30, 40, 50, 56, 60, 70, 80, 90, 100, 110, 120, 140, 160, 180, 240];
  for (const mi of minutos) {
    const ms = sunset + mi * 60e3;
    constAt(ms);
    const sem = sonda(ms, "0"), com = sonda(ms, "2000"), F = com.F;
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
    const linha = { min: mi, sol: +sunElevAt(ms, SITE.lat, SITE.lon).toFixed(1), zenite_sem: Math.round(sem.zenite), zenite_com: Math.round(com.zenite), cortes: [] };
    cortes.forEach((a, i) => {
      gl.bindFramebuffer(gl.FRAMEBUFFER, cntSum.fb); gl.drawBuffers([gl.COLOR_ATTACHMENT0]); gl.clearBufferfv(gl.COLOR, 0, [0, 0, 0, 0]);
      gl.uniform2f(S.uBand, Math.sin(a * D2R), 1.0001);
      gl.drawArrays(gl.POINTS, 0, SAT_MAX);
      gl.readBuffer(gl.COLOR_ATTACHMENT0); gl.readPixels(0, 0, CNT_N, CNT_N, gl.RGBA, gl.FLOAT, cntBuf);
      let n = 0, f = 0, lit = 0, seen = 0;
      for (let q = 0; q < cntBuf.length; q += 4) { n += cntBuf[q]; f += cntBuf[q + 1]; lit += cntBuf[q + 2]; seen += cntBuf[q + 3]; }
      const omega = 2 * Math.PI * (1 - Math.sin(a * D2R));
      linha.cortes.push({ acima_de: a, satelites: Math.round(n), iluminados: Math.round(lit), visiveis: Math.round(seen), iluminancia_lux: f * 1e-13,
        direta_S10: Math.round(f * 1e-13 / omega / S10), natural_sem_S10: Math.round(sem.media[i]), natural_com_S10: Math.round(com.media[i]) });
    });
    gl.disable(gl.BLEND); gl.bindVertexArray(null); gl.bindBuffer(gl.ARRAY_BUFFER, quad);
    out.push(linha);
  }
  ui.layers.value = "2000"; glow.key = "";
  return JSON.stringify(out);
})()
