// Zenith sky brightness (mag/arcsec², V) through twilight and at midnight, without satellites, at a site given by
// window.__LOCAL = { lat, lon, h (km), poluicao (true/false) }. Without __LOCAL, uses the Chapada dos Veadeiros.
// New-moon night of August 2040, the same as in the paper.
(() => {
  const L = window.__LOCAL || { lat: SITE.lat, lon: SITE.lon, h: SITE.h, poluicao: true, relevo: SITE.style };
  mode = "ground"; obsLat = L.lat * D2R; obsLon = L.lon * D2R; obsH = L.h; terrStyle = L.relevo || 0;
  if (!L.poluicao) glowFor = () => ({ z: 0, h: new Array(16).fill(0) });
  ui.layers.value = "0"; glow.key = "";
  const dia = newMoonDay(2040), out = { local: L, ar: airLevel, crepusculo: [] };
  let t18 = 0;
  for (const sol of [-6, -9, -10, -12, -13, -14, -15, -16, -18]) {
    const ms = findSunset(L.lat, L.lon, dia, sol);
    renderProbe(ms);
    out.crepusculo.push([sol, +probeSky(90, 0).toFixed(2)]);
    t18 = ms;
  }
  const meia = findMidnight(L.lat, L.lon, t18);
  renderProbe(meia);
  out.meia_noite = +probeSky(90, 0).toFixed(2);
  out.sol_meia_noite = +sunElevAt(meia, L.lat, L.lon).toFixed(1);
  ui.layers.value = "2000"; glow.key = "";
  return JSON.stringify(out);
})()
