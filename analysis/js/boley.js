// Conditions of Table 2 of Boley, Lawler and Rein (2026): 30° S, night of 9 to 10 June 2040,
// at 17:30, 18:00, 18:30 and 19:00 mean solar time. Ideal dark site.
// Returns per instant: [Sun altitude, above, sunlit, > 30°, visible by the criterion of the paper, brightest, zenith background].
(async () => {
  const wait = ms => new Promise(r => setTimeout(r, ms));
  const api = window.OXAPI;
  ui.mode.value = "video"; ui.mode.onchange();
  await wait(500);
  api.setResolution(1920, 1080);
  await api.prepare(() => {}, () => false);
  const k = api.timeline.scenes.findIndex(s => s.title === "2040");
  api.renderComposite(api.timeline.starts[k] + api.timeline.scenes[k].duration / 2);
  glowFor = () => ({ z: 0, h: new Array(16).fill(0) });
  terrStyle = 0; obsH = 1.1738; const LON = -47.51; obsLon = LON * D2R; obsLat = -30 * D2R;
  const noon = Date.UTC(2040, 5, 9, 12) - LON / 15 * 3600e3;   // night of 9 to 10 June 2040 (new moon)
  satCount = 1000000; constAt(noon + 12 * 3600e3); glow.key = "";
  const out = {};
  for (const m of [330, 360, 390, 420]) {
    const t = noon + m * 60e3, c = countSats(t, satCount, 2000);
    out[m] = [+sunElevAt(t, -30, LON).toFixed(1), Math.round(c.inSky), Math.round(c.above), Math.round(c.above30), Math.round(c.naked), +c.best.toFixed(2), +c.sb.toFixed(2)];
  }
  return JSON.stringify(out);
})()
