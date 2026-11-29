// Contagem a cada 3 minutos na noite de lua nova de 2040 na Chapada dos Veadeiros,
// de 1 hora antes do pôr do sol a 1 hora depois do nascer (Figura 9 do artigo).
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
  const ev = {};
  for (const d of [-6, -12, -18]) { ev["dusk" + (-d)] = findSunset(SITE.lat, SITE.lon, day, d); ev["dawn" + (-d)] = findSunrise(SITE.lat, SITE.lon, Y.tMid, d); }
  const a = sunset - 1 * 3600e3, b = sunrise + 1 * 3600e3, step = 3 * 60e3;
  const rows = [];
  const t0 = performance.now();
  glow.key = "";
  for (let t = a; t <= b + 1; t += step) {
    const c = countSats(t, satCount, 2000);
    rows.push({ t, el: +sunElevAt(t, SITE.lat, SITE.lon).toFixed(2), inSky: Math.round(c.inSky), above: Math.round(c.above), naked: Math.round(c.naked), best: +c.best.toFixed(2), sb: +c.sb.toFixed(2) });
  }
  return JSON.stringify({ sunset, sunrise, tMid: Y.tMid, t0: Y.t0, tDawn: Y.tDawn, ev, satCount, secs: (performance.now() - t0) / 1000, rows });
})()
