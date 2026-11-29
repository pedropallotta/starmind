// Brilho do fundo do céu na cena de 2040, em S10, com e sem a luz dos satélites espalhada pela atmosfera.
// Direções: zênite; 30° de elevação a leste; 15° de elevação a leste. Média de 3 × 3 pixels da sonda.
(async () => {
  const wait = ms => new Promise(r => setTimeout(r, ms));
  const api = window.OXAPI;
  ui.mode.value = "video"; ui.mode.onchange();
  await wait(500);
  api.setResolution(1920, 1080);
  await api.prepare(() => {}, () => false);
  const k = api.timeline.scenes.findIndex(s => s.title === "2040");
  const tm = api.timeline.starts[k] + api.timeline.scenes[k].duration / 2;
  api.renderComposite(tm);
  const t = simTime;
  const read = (el, az) => {
    const fr = (90 - el) / 90, a = az * D2R;
    const x = Math.round((0.5 - 0.5 * fr * Math.sin(a)) * PROBE_N - 0.5), y = Math.round((0.5 + 0.5 * fr * Math.cos(a)) * PROBE_N - 0.5);
    const px = new Float32Array(36);
    gl.bindFramebuffer(gl.FRAMEBUFFER, probe.fb); gl.readBuffer(gl.COLOR_ATTACHMENT0);
    gl.readPixels(x - 1, y - 1, 3, 3, gl.RGBA, gl.FLOAT, px);
    let L = 0; for (let i = 0; i < 36; i += 4) L += 0.2126 * px[i] + 0.7152 * px[i + 1] + 0.0722 * px[i + 2];
    return Math.round(L / 9 / 1.225e-11);
  };
  const dirs = [[90, 0], [30, 90], [15, 90]], out = {};
  glow.key = ""; renderProbe(t); out.com = dirs.map(d => read(...d));
  const lv = ui.layers.value; ui.layers.value = "0"; glow.key = ""; renderProbe(t); out.sem = dirs.map(d => read(...d)); ui.layers.value = lv;
  return JSON.stringify(out);
})()
