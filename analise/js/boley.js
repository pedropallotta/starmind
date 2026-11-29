// Condições da Tabela 2 de Boley, Lawler e Rein (2026): 30° S, noite de 9 para 10 de junho de 2040,
// às 17:30, 18:00, 18:30 e 19:00 de hora solar média. Local escuro ideal.
// Devolve por instante: [altura do Sol, acima, iluminados, > 30°, visíveis pelo critério do artigo, mais brilhante, fundo no zênite].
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
  const noon = Date.UTC(2040, 5, 9, 12) - LON / 15 * 3600e3;   // noite de 9 para 10 de junho de 2040 (lua nova)
  satCount = 1000000; constAt(noon + 12 * 3600e3); glow.key = "";
  const out = {};
  for (const m of [330, 360, 390, 420]) {
    const t = noon + m * 60e3, c = countSats(t, satCount, 2000);
    out[m] = [+sunElevAt(t, -30, LON).toFixed(1), Math.round(c.inSky), Math.round(c.above), Math.round(c.above30), Math.round(c.naked), +c.best.toFixed(2), +c.sb.toFixed(2)];
  }
  return JSON.stringify(out);
})()
