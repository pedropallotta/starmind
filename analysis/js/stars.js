// Stars of the Yale Bright Star Catalogue visible by the same criterion as the satellites (Table 7 of the paper),
// with the sky background computed with and without the satellite light. Extinction of 0.25 mag per airmass (Kasten and Young, 1989).
(async () => {
  const wait = ms => new Promise(r => setTimeout(r, ms));
  const api = window.OXAPI;
  ui.mode.value = "video"; ui.mode.onchange();
  await wait(500);
  api.setResolution(1920, 1080);
  await api.prepare(() => {}, () => false);
  const k = api.timeline.scenes.findIndex(s => s.title === "2040");
  api.renderComposite(api.timeline.starts[k] + api.timeline.scenes[k].duration / 2);
  const Y = YEARS.find(y => y.y === 2040);
  const ST = window.STARMIND_ESTRELAS, nS = ST.length / 4, sv = new Float32Array(nS * 3);
  for (let i = 0; i < nS; i++) { const ra = ST[i * 4] * D2R, de = ST[i * 4 + 1] * D2R; sv[i * 3] = Math.cos(de) * Math.cos(ra); sv[i * 3 + 1] = Math.cos(de) * Math.sin(ra); sv[i * 3 + 2] = Math.sin(de); }
  const buf = new Float32Array(PROBE_N * PROBE_N * 4), KEXT = 0.25;
  function estrelas(ms) {
    const F = renderProbe(ms), M = precessionMatrix(julian(ms));
    gl.bindFramebuffer(gl.FRAMEBUFFER, probe.fb); gl.readBuffer(gl.COLOR_ATTACHMENT0);
    gl.readPixels(0, 0, PROBE_N, PROBE_N, gl.RGBA, gl.FLOAT, buf);
    const o = [0, 0, 0];   // criterion of the paper, m<6 with extinction, above the horizon in the catalog
    for (let i = 0; i < nS; i++) {
      const x = sv[i * 3], y = sv[i * 3 + 1], z = sv[i * 3 + 2];
      const s = [M[0] * x + M[3] * y + M[6] * z, M[1] * x + M[4] * y + M[7] * z, M[2] * x + M[5] * y + M[8] * z];
      const se = v3.dot(s, F.upG); if (se <= 0) continue;
      o[2]++;
      const el = Math.asin(Math.min(1, se)) / D2R, X = 1 / (se + 0.50572 * Math.pow(el + 6.07995, -1.6364)), m = ST[i * 4 + 2] + KEXT * X;
      if (m < 6) o[1]++;
      const az = Math.atan2(v3.dot(s, F.east), v3.dot(s, F.north)), fr = (90 - el) / 90;
      const px = Math.max(0, Math.min(PROBE_N - 1, Math.round((0.5 - 0.5 * fr * Math.sin(az)) * PROBE_N - 0.5)));
      const py = Math.max(0, Math.min(PROBE_N - 1, Math.round((0.5 + 0.5 * fr * Math.cos(az)) * PROBE_N - 0.5)));
      const q = (py * PROBE_N + px) * 4, L = 0.2126 * buf[q] + 0.7152 * buf[q + 1] + 0.0722 * buf[q + 2];
      if (m < nakedEyeLimit(skyMag(Math.max(L, 1e-14)))) o[0]++;
    }
    return o;
  }
  const out = [];
  const tempos = [["18:59 (Sol a -14)", Y.t0 + 7000], ["19:30", Y.t0 + 7000 + 31 * 60e3], ["20:00", Y.t0 + 7000 + 61 * 60e3], ["meia-noite", Y.tMid], ["05:32 (Sol a -14)", Y.tDawn + 7000]];
  for (const [nome, t] of tempos) {
    const lv = ui.layers.value;
    glow.key = ""; const com = estrelas(t), sat = Math.round(countSats(t, satCount, 2000).naked);
    ui.layers.value = "0"; glow.key = ""; const sem = estrelas(t); ui.layers.value = lv; glow.key = "";
    out.push({ nome, sol: +sunElevAt(t, SITE.lat, SITE.lon).toFixed(1), satelites: sat, estrelasCom: com[0], estrelasSem: sem[0], estrelasV6: com[1], catalogoAcima: com[2] });
  }
  return JSON.stringify(out);
})()
