// Contagens de cada cena de solo do roteiro (as mesmas que o vídeo mostra).
// Devolve [cena, acima do horizonte, iluminados, iluminados acima de 30°, visíveis a olho nu, magnitude do mais brilhante].
(async () => {
  const wait = ms => new Promise(r => setTimeout(r, ms));
  const api = window.OXAPI;
  ui.mode.value = "video"; ui.mode.onchange();
  await wait(500);
  api.setResolution(1920, 1080);
  await api.prepare(() => {}, () => false);
  return JSON.stringify(api.counts.map(c => [c.cena, c.inSky, c.above, c.above30, c.naked, c.best && +c.best.toFixed(2)]));
})()
