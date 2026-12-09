// Sky background brightness in several directions, without satellites and without the Moon, on the 2026 new-moon night at the Chapada,
// with the Sun at -6°, -9°, -12°, -14°, -15° and -18° at dusk. Ideal dark site (no light pollution, flat horizon).
// Directions: elevations of 10°, 30°, 50°, 70° and 90°; azimuths from 0° to 180° measured from the azimuth of the Sun,
// mean of both sides. Values in S10, mean of 3 × 3 pixels of the all-sky probe.
(async () => {
  const wait = ms => new Promise(r => setTimeout(r, ms));
  const api = window.OXAPI;
  ui.mode.value = "video"; ui.mode.onchange();
  await wait(500);
  api.setResolution(1920, 1080);
  await api.prepare(() => {}, () => false);
  const k = api.timeline.scenes.findIndex(s => s.title === "2026");
  api.renderComposite(api.timeline.starts[k] + api.timeline.scenes[k].duration / 2);   // ground, no satellites
  glowFor = () => ({ z: 0, h: new Array(16).fill(0) });
  terrStyle = 0; ui.layers.value = "0";
  const day = newMoonDay(2026);
  const px = new Float32Array(36);
  const ler = (el, az) => {
    const fr = (90 - el) / 90, a = az * D2R;
    const x = Math.round((0.5 - 0.5 * fr * Math.sin(a)) * PROBE_N - 0.5), y = Math.round((0.5 + 0.5 * fr * Math.cos(a)) * PROBE_N - 0.5);
    gl.bindFramebuffer(gl.FRAMEBUFFER, probe.fb); gl.readBuffer(gl.COLOR_ATTACHMENT0);
    gl.readPixels(x - 1, y - 1, 3, 3, gl.RGBA, gl.FLOAT, px);
    let L = 0; for (let i = 0; i < 36; i += 4) L += 0.2126 * px[i] + 0.7152 * px[i + 1] + 0.0722 * px[i + 2];
    return L / 9 / 1.225e-11;
  };
  const ELS = [10, 30, 50, 70, 90], ZS = [0, 22.5, 45, 90, 135, 180], out = [];
  for (const H of [-6, -9, -12, -14, -15, -18]) {
    const t = findSunset(SITE.lat, SITE.lon, day, H);
    glow.key = "";
    const F = renderProbe(t), sd = sunECI(julian(t)).dir;
    const azSol = Math.atan2(v3.dot(sd, F.east), v3.dot(sd, F.north)) / D2R;
    const linha = { H, solAltura: +sunElevAt(t, SITE.lat, SITE.lon).toFixed(2), solAzimute: +((azSol + 360) % 360).toFixed(1), hora: new Date(t - 3 * 3600e3).toISOString().slice(11, 16), S10: {} };
    for (const Z of ZS) linha.S10[Z] = ELS.map(el => +((ler(el, azSol + Z) + ler(el, azSol - Z)) / 2).toFixed(1));
    out.push(linha);
  }
  return JSON.stringify({ elevacoes: ELS, azimutes: ZS, linhas: out });
})()
