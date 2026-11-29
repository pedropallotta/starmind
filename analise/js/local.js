// Picos do anoitecer e do amanhecer na noite de referência de 2040, em quatro configurações do local:
// real; sem poluição luminosa; relevo plano; ideal (as duas coisas). Contagem a cada 1 minuto em torno dos picos.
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
  const day = newMoonDay(2040);
  const sunset = findSunset(SITE.lat, SITE.lon, day, -0.833);
  const sunrise = findSunrise(SITE.lat, SITE.lon, Y.tMid, -0.833);
  const glow0 = glowFor, terr0 = terrStyle, h0 = obsH;
  const hhmm = t => new Date(t - 3 * 3600e3).toISOString().slice(11, 16);
  const cfgs = [
    ["real", () => { glowFor = glow0; terrStyle = terr0; obsH = h0; }],
    ["sem poluicao luminosa", () => { glowFor = () => ({ z: 0, h: new Array(16).fill(0) }); terrStyle = terr0; obsH = h0; }],
    ["relevo plano", () => { glowFor = glow0; terrStyle = 0; obsH = h0; }],
    ["ideal (sem poluicao, plano)", () => { glowFor = () => ({ z: 0, h: new Array(16).fill(0) }); terrStyle = 0; obsH = h0; }],
  ];
  const out = { sunset: hhmm(sunset), sunrise: hhmm(sunrise), h0, terr0, cfg: [] };
  const t0 = performance.now();
  for (const [nome, set] of cfgs) {
    set(); prepStamp++; glow.key = "";
    const res = { nome };
    for (const [lado, a, b] of [["anoitecer", sunset + 20 * 60e3, sunset + 110 * 60e3], ["amanhecer", sunrise - 110 * 60e3, sunrise - 20 * 60e3]]) {
      let best = null; const serie = [];
      for (let t = a; t <= b; t += 60e3) {
        const c = countSats(t, satCount, 2000);
        const r = { h: hhmm(t), sol: +sunElevAt(t, SITE.lat, SITE.lon).toFixed(2), vis: Math.round(c.naked), ilum: Math.round(c.above), ceu: Math.round(c.inSky), sb: +c.sb.toFixed(2) };
        serie.push(r); if (!best || r.vis > best.vis) best = r;
      }
      // média de 5 min em torno do pico, para tirar a flutuação de amostra
      const i = serie.indexOf(best), viz = serie.slice(Math.max(0, i - 2), i + 3);
      res[lado] = { pico: best, media5: Math.round(viz.reduce((s, r) => s + r.vis, 0) / viz.length), a14: serie.reduce((p, r) => Math.abs(r.sol + 14) < Math.abs(p.sol + 14) ? r : p) };
    }
    const cd = countSats(Y.t0, satCount, 2000), ca = countSats(Y.tDawn, satCount, 2000);
    res.cenas = { anoitecer: Math.round(cd.naked), amanhecer: Math.round(ca.naked) };
    out.cfg.push(res);
  }
  out.secs = (performance.now() - t0) / 1000;
  return JSON.stringify(out);
})()
