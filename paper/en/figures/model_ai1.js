// Figure of the AI1 model (fig_model.jpg): the video scene "Órbita 2040, teleobjetiva" (orbit 2040, telephoto), read before compositing.
// Returns the linear luminance of the 3D shape (shape texture, already with the eye blur), cropped to the
// satellite's box. window.__MODELO = { fracao } picks the instant within the scene (0 = start, 1 = end).
// Panel (b) runs in a variant in which the shape emits the albedo of each surface (make_model.py).
(async () => {
  const wait = ms => new Promise(r => setTimeout(r, ms));
  const api = window.OXAPI;
  const cfg = window.__MODELO || { fracao: 0.5 };
  ui.mode.value = "video"; ui.mode.onchange();
  await wait(500);
  api.setResolution(1920, 1080);
  // only the telephoto scene in the sequence: preparation measures the exposure of every video frame, and that of
  // the other scenes is not used (the figure reads the linear luminance, before exposure)
  const titulo = "Órbita 2040, teleobjetiva";
  const todas = api.timeline.all || api.timeline.scenes;
  if (!todas.some(s => s.title === titulo)) throw new Error("cena não encontrada: " + titulo);
  if (!api.setDurations(todas.map(s => (s.title === titulo ? s.duration || 12 : 0)))) throw new Error("setDurations recusou");
  await api.prepare(() => {}, () => false);
  vopts.captions = false;
  const k = api.timeline.scenes.findIndex(s => s.title === titulo);
  if (k < 0) throw new Error("cena não encontrada: " + titulo);
  const t = api.timeline.starts[k] + api.timeline.scenes[k].duration * cfg.fracao;
  api.renderComposite(t);
  if (!MESH.n || !MESH.box) throw new Error("a forma 3D não foi desenhada nesta cena");
  // shape box in HDR pixels (origin at bottom left, as in WebGL)
  const [x0, y0, x1, y1] = MESH.box.b2, w = x1 - x0, h = y1 - y0;
  const T = meshTargets(), px = new Float32Array(w * h * 4);
  gl.bindFramebuffer(gl.READ_FRAMEBUFFER, T.a.fb);
  gl.readPixels(x0, y0, w, h, gl.RGBA, gl.FLOAT, px);
  gl.bindFramebuffer(gl.READ_FRAMEBUFFER, null);
  // luminance (Rec. 709 weights), top row first
  const lum = new Float32Array(w * h);
  for (let y = 0; y < h; y++)
    for (let x = 0; x < w; x++) {
      const i = ((h - 1 - y) * w + x) * 4;
      lum[y * w + x] = 0.2126 * px[i] + 0.7152 * px[i + 1] + 0.0722 * px[i + 2];
    }
  const bytes = new Uint8Array(lum.buffer);
  let bin = "";
  for (let i = 0; i < bytes.length; i += 0x8000) bin += String.fromCharCode.apply(null, bytes.subarray(i, i + 0x8000));
  return JSON.stringify({
    w, h, lum: btoa(bin),
    info: { cena: titulo, fracao: cfg.fracao, hdr: [hdr.w, hdr.h], distancia_km: +MESH.nearest.toFixed(1), campo_graus: +(fov / D2R).toFixed(3), formas: MESH.n },
  });
})()
