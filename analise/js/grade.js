// Grade de latitudes e épocas do ano: contagem a cada 5 minutos, por 24 horas, em 0°, 14,13° S, 30° S e 50° S,
// nas luas novas mais próximas do solstício de junho, do equinócio de setembro e do solstício de dezembro.
// Local escuro ideal: sem poluição luminosa, horizonte plano, mesma altitude e mesmo ar da Chapada.
// Com window.__VARIANTE (contagem por corte de magnitude), as colunas 2 a 5 passam a ser m < 3, 4, 5 e 6.
// Opções (definidas antes do roteiro): window.__LATS (lista de latitudes), window.__LON (longitude),
// window.__EPOCAS (índices das épocas: 0 = junho, 1 = outubro, 2 = janeiro), window.__SEM_ESTRELAS (não conta estrelas).
// Linha: [minuto desde o meio-dia solar, altura do Sol, acima, iluminados, iluminados > 30°, visíveis, estrelas...].
(async () => {
  const wait = ms => new Promise(r => setTimeout(r, ms));
  const api = window.OXAPI;
  ui.mode.value = "video"; ui.mode.onchange();
  await wait(500);
  api.setResolution(1920, 1080);
  await api.prepare(() => {}, () => false);
  const k = api.timeline.scenes.findIndex(s => s.title === "2040");
  api.renderComposite(api.timeline.starts[k] + api.timeline.scenes[k].duration / 2);   // solo, 1.000.000 de satélites
  // local escuro ideal: sem poluição luminosa, relevo plano, mesma altitude e mesmo ar da Chapada
  glowFor = () => ({ z: 0, h: new Array(16).fill(0) });
  terrStyle = 0; obsH = 1.1738; const LON = window.__LON ?? -47.51; obsLon = LON * D2R;
  const VAR = !!window.__VARIANTE;
  // estrelas: vetores J2000
  const ST = window.STARMIND_ESTRELAS, nS = ST.length / 4, sv = new Float32Array(nS * 3);
  for (let i = 0; i < nS; i++) { const ra = ST[i * 4] * D2R, de = ST[i * 4 + 1] * D2R; sv[i * 3] = Math.cos(de) * Math.cos(ra); sv[i * 3 + 1] = Math.cos(de) * Math.sin(ra); sv[i * 3 + 2] = Math.sin(de); }
  const buf = new Float32Array(PROBE_N * PROBE_N * 4), KEXT = 0.25;
  function estrelas(ms) {
    const F = frameState(ms, true), M = precessionMatrix(julian(ms));
    gl.bindFramebuffer(gl.FRAMEBUFFER, probe.fb); gl.readBuffer(gl.COLOR_ATTACHMENT0);
    gl.readPixels(0, 0, PROBE_N, PROBE_N, gl.RGBA, gl.FLOAT, buf);
    const o = [0, 0, 0, 0, 0];
    for (let i = 0; i < nS; i++) {
      const x = sv[i * 3], y = sv[i * 3 + 1], z = sv[i * 3 + 2];
      const s = [M[0] * x + M[3] * y + M[6] * z, M[1] * x + M[4] * y + M[7] * z, M[2] * x + M[5] * y + M[8] * z];
      const se = v3.dot(s, F.upG); if (se <= 0) continue;
      const el = Math.asin(Math.min(1, se)) / D2R;
      const X = 1 / (se + 0.50572 * Math.pow(el + 6.07995, -1.6364));
      const m = ST[i * 4 + 2] + KEXT * X;
      if (m < 3) o[1]++; if (m < 4) o[2]++; if (m < 5) o[3]++; if (m < 6) o[4]++;
      const az = Math.atan2(v3.dot(s, F.east), v3.dot(s, F.north)), fr = (90 - el) / 90;
      const px = Math.max(0, Math.min(PROBE_N - 1, Math.round((0.5 - 0.5 * fr * Math.sin(az)) * PROBE_N - 0.5)));
      const py = Math.max(0, Math.min(PROBE_N - 1, Math.round((0.5 + 0.5 * fr * Math.cos(az)) * PROBE_N - 0.5)));
      const q = (py * PROBE_N + px) * 4, L = 0.2126 * buf[q] + 0.7152 * buf[q + 1] + 0.0722 * buf[q + 2];
      if (m < nakedEyeLimit(skyMag(Math.max(L, 1e-14)))) o[0]++;
    }
    return o;
  }
  function luaNova(alvo) {   // dia de lua nova mais próximo da data-alvo (UTC)
    let best = alvo, e0 = 9;
    for (let d = -15; d <= 15; d++) { const t = alvo + d * 864e5, e = Math.acos(v3.dot(sunECI(julian(t)).dir, moonECI(julian(t)).dir)); if (e < e0) { e0 = e; best = t; } }
    return best;
  }
  const LATS = window.__LATS || [0, -14.13, -30, -50];
  const EST = [["solstício de junho", Date.UTC(2040, 5, 21, 3)], ["equinócio de setembro", Date.UTC(2040, 8, 22, 3)], ["solstício de dezembro", Date.UTC(2040, 11, 21, 3)]];
  const out = [], t0 = performance.now();
  for (const [nome, alvo] of EST.filter((e, i) => !window.__EPOCAS || window.__EPOCAS.includes(i))) {
    const dia = luaNova(alvo), d0 = new Date(dia);
    // meio-dia solar médio local do dia anterior à noite escolhida
    const noon = Date.UTC(d0.getUTCFullYear(), d0.getUTCMonth(), d0.getUTCDate() - 1, 12) - LON / 15 * 3600e3;
    for (const lat of LATS) {
      obsLat = lat * D2R; satCount = 1000000; constAt(noon + 12 * 3600e3); glow.key = "";
      const rows = [];
      for (let m = 0; m <= 24 * 60; m += 5) {
        const t = noon + m * 60e3, c = countSats(t, satCount, 2000);
        const r = [m, +sunElevAt(t, lat, LON).toFixed(2), Math.round(c.inSky), Math.round(c.above), Math.round(c.above30), Math.round(c.naked)];
        if (!VAR && !window.__SEM_ESTRELAS) r.push(...estrelas(t));
        rows.push(r);
      }
      out.push({ estacao: nome, data: new Date(noon + 12 * 3600e3).toISOString().slice(0, 10), lat, rows });
    }
  }
  return JSON.stringify({ variante: VAR, secs: (performance.now() - t0) / 1000, out });
})()
