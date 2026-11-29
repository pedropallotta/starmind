// Satélites visíveis por camada orbital nos picos do anoitecer e do amanhecer, a 14,13° S, local escuro ideal.
// Exige a variante do Starmind.html feita por camadas.py, em que a contagem devolve, nesta ordem:
//   rand = camadas 1, 3 e 5 (30° de inclinação); sso2 = camada 2; drift4 = camada 4; sso6 = camada 6.
// Com window.__SOL_VERDADEIRO, os planos das camadas 2 e 6 são deslocados para seguir o Sol verdadeiro.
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
  terrStyle = 0; obsH = 1.1738; const LON = -47.51, LAT = -14.13; obsLon = LON * D2R; obsLat = LAT * D2R;
  function luaNova(alvo) {
    let best = alvo, e0 = 9;
    for (let d = -15; d <= 15; d++) { const t = alvo + d * 864e5, e = Math.acos(v3.dot(sunECI(julian(t)).dir, moonECI(julian(t)).dir)); if (e < e0) { e0 = e; best = t; } }
    return best;
  }
  const ALVOS = [Date.UTC(2040, 5, 21, 3), Date.UTC(2040, 7, 8, 3), Date.UTC(2040, 8, 22, 3), Date.UTC(2040, 11, 21, 3)];
  const out = [];
  const hs = m => { m = (m + 720) % 1440; return String(Math.floor(m / 60)).padStart(2, "0") + ":" + String(m % 60).padStart(2, "0"); };
  for (const alvo of ALVOS) {
    const d0 = new Date(luaNova(alvo));
    const noon = Date.UTC(d0.getUTCFullYear(), d0.getUTCMonth(), d0.getUTCDate() - 1, 12) - LON / 15 * 3600e3;
    satCount = 1000000; constAt(noon + 12 * 3600e3); glow.key = "";
    let eot = null;
    {   // equação do tempo desta noite (minutos): Sol verdadeiro menos Sol médio, em ascensão reta
      const tm = noon + 12 * 3600e3, sd = sunECI(julian(tm)).dir;
      let dRA = Math.atan2(sd[1], sd[0]) - meanSunRA(tm); dRA -= 2 * Math.PI * Math.round(dRA / (2 * Math.PI));
      eot = +(-dRA / D2R * 4).toFixed(2);
      if (window.__SOL_VERDADEIRO) {   // teste: planos heliossíncronos (camadas 2 e 6) presos ao Sol verdadeiro, em vez do Sol médio
        
        for (let i = 1; i < SAT_MAX; i += 2) { const blk = satBlock(i); if (blk !== 1) sat.data[i * 4 + 2] += dRA; }
        uploadConstellation(); glow.key = "";
      }
    }
    const rows = [];
    for (let m = 300; m <= 1140; m += 2) {
      const t = noon + m * 60e3, el = sunElevAt(t, LAT, LON);
      if (el > -6 || el < -24) continue;
      const c = countSats(t, satCount, 2000);
      rows.push({ m, h: hs(m), sol: +el.toFixed(2), rand: Math.round(c.inSky), sso2: Math.round(c.above), drift4: Math.round(c.above30), sso6: Math.round(c.naked) });
    }
    rows.forEach(r => r.tot = r.rand + r.sso2 + r.drift4 + r.sso6);
    const res = { data: new Date(noon + 12 * 3600e3).toISOString().slice(0, 10), equacaoDoTempo_min: eot };
    for (const [lado, f] of [["anoitecer", r => r.m < 720], ["amanhecer", r => r.m >= 720]]) {
      const s = rows.filter(f);
      res[lado] = { pico: s.reduce((p, r) => r.tot > p.tot ? r : p), a14: s.reduce((p, r) => Math.abs(r.sol + 14) < Math.abs(p.sol + 14) ? r : p) };
    }
    out.push(res);
  }
  return JSON.stringify(out);
})()
