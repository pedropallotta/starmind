// Counts of each ground scene of the timeline (the same ones the video shows).
// Returns [scene, above the horizon, sunlit, sunlit above 30°, visible to the naked eye, magnitude of the brightest].
(async () => {
  const wait = ms => new Promise(r => setTimeout(r, ms));
  const api = window.OXAPI;
  ui.mode.value = "video"; ui.mode.onchange();
  await wait(500);
  api.setResolution(1920, 1080);
  await api.prepare(() => {}, () => false);
  return JSON.stringify(api.counts.map(c => [c.cena, c.inSky, c.above, c.above30, c.naked, c.best && +c.best.toFixed(2)]));
})()
