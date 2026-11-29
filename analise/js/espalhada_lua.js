// Teste do módulo da luz espalhada dos satélites (FS_GLOW) com a Lua cheia no lugar dos satélites.
// A mesma fonte é calculada de dois modos: pelo modelo completo da atmosfera (o que faz o céu da simulação, em
// atmosfera esférica) e pelo módulo dos satélites (atmosfera plana, fonte no centro de uma célula de 5,6° do mapa). O roteiro em Python compara os dois com Krisciunas e Schaefer (1991).
// Local: Chapada dos Veadeiros, noite de lua cheia de agosto de 2040, Sol a mais de 20° abaixo do horizonte.
(() => {
  mode = "ground"; obsLat = SITE.lat * D2R; obsLon = SITE.lon * D2R; obsH = SITE.h; terrStyle = SITE.style;
  const S10 = 1.225e-11, FONTE = 1e-8;      // fonte do teste: 1e-8 da irradiância solar (cabe em meia precisão); o resultado é linear
  const lum = (p, k) => 0.2126 * p[k] + 0.7152 * p[k + 1] + 0.0722 * p[k + 2];
  // a Lua pode ser desligada no modelo completo
  const luaOriginal = moonLight;
  let semLua = false;
  moonLight = (jd, s) => { const m = luaOriginal(jd, s); return semLua ? Object.assign({}, m, { rel: 0 }) : m; };
  // noite de lua cheia: maior elongação entre 1º de agosto e 15 de setembro de 2040
  let cheia = 0, eMax = 0;
  for (let h = 0; h < 46 * 24; h++) {
    const t = Date.UTC(2040, 7, 1) + h * 3600e3, e = Math.acos(v3.dot(sunECI(julian(t)).dir, moonECI(julian(t)).dir));
    if (e > eMax) { eMax = e; cheia = t; }
  }
  const local = (ms, dir) => {
    const F = frameState(ms, true), se = v3.dot(dir, F.upG);
    return { F, el: Math.asin(se) / D2R, az: (Math.atan2(v3.dot(dir, F.east), v3.dot(dir, F.north)) / D2R + 360) % 360 };
  };
  // instantes com a Lua perto de 60°, 45°, 30° e 20° de elevação, de noite fechada
  // window.__LUA = { alvos: [...], els: [...] } troca as elevações da Lua e das direções (luz_espalhada_baixa.py)
  const CFG = window.__LUA || {};
  const alvos = CFG.alvos || [60, 45, 30, 20], escolhidos = alvos.map(() => [1e9, 0]);
  for (let m = -14 * 60; m <= 14 * 60; m += 2) {
    const ms = cheia + m * 60e3;
    if (sunElevAt(ms, SITE.lat, SITE.lon) > -20) continue;
    const el = local(ms, moonECI(julian(ms)).dir).el;
    alvos.forEach((a, i) => { if (Math.abs(el - a) < escolhidos[i][0]) escolhidos[i] = [Math.abs(el - a), ms]; });
  }
  const px = new Float32Array(PROBE_N * PROBE_N * 4), gpx = new Float32Array(48 * 48 * 4), mapa = new Float32Array(256 * 256 * 4);
  const sonda = ms => {
    const F = renderProbe(ms);
    gl.bindFramebuffer(gl.FRAMEBUFFER, probe.fb); gl.readBuffer(gl.COLOR_ATTACHMENT0);
    gl.readPixels(0, 0, PROBE_N, PROBE_N, gl.RGBA, gl.FLOAT, px);
    return F;
  };
  const lerSonda = (el, az) => {       // média de 3 × 3 pixels, como probeSky
    const fr = (90 - el) / 90, a = az * D2R;
    const x = Math.round((0.5 - 0.5 * fr * Math.sin(a)) * PROBE_N - 0.5), y = Math.round((0.5 + 0.5 * fr * Math.cos(a)) * PROBE_N - 0.5);
    let L = 0;
    for (let j = -1; j <= 1; j++) for (let i = -1; i <= 1; i++) L += lum(px, ((y + j) * PROBE_N + x + i) * 4);
    return L / 9 / S10;
  };
  const lerModulo = (el, az) => {      // interpolação bilinear no mapa de 48 × 48 do módulo
    const fr = (90 - el) / 90, a = az * D2R;
    const u = (0.5 - 0.5 * fr * Math.sin(a)) * 48 - 0.5, v = (0.5 + 0.5 * fr * Math.cos(a)) * 48 - 0.5;
    const x0 = Math.max(0, Math.min(46, Math.floor(u))), y0 = Math.max(0, Math.min(46, Math.floor(v))), fx = u - x0, fy = v - y0;
    const g = (x, y) => lum(gpx, (y * 48 + x) * 4);
    return ((1 - fx) * (1 - fy) * g(x0, y0) + fx * (1 - fy) * g(x0 + 1, y0) + (1 - fx) * fy * g(x0, y0 + 1) + fx * fy * g(x0 + 1, y0 + 1)) / S10;
  };
  const out = [];
  ui.layers.value = "0"; glow.key = "";                     // sem satélites
  for (const [, ms] of escolhidos.filter((e, i) => escolhidos.findIndex(x => x[1] === e[1]) === i)) {
    const jd = julian(ms), F0 = frameState(ms, true), ml = luaOriginal(jd, F0.sun), lua = local(ms, ml.dir);
    semLua = false; sonda(ms);
    const dirs = [];
    for (const el of (CFG.els || [90, 60, 45, 30, 20])) for (const daz of (el === 90 ? [0] : [0, 90, 180, 270])) {
      const az = (lua.az + daz) % 360, e = el * D2R, a = az * D2R, le = lua.el * D2R, la = lua.az * D2R;
      const rho = Math.acos(Math.sin(e) * Math.sin(le) + Math.cos(e) * Math.cos(le) * Math.cos(a - la)) / D2R;
      if (rho >= 15) dirs.push({ el, az: +az.toFixed(1), rho: +rho.toFixed(1), completo_com: lerSonda(el, az) });
    }
    semLua = true; sonda(ms);
    dirs.forEach(d => { d.completo_sem = lerSonda(d.el, d.az); });
    semLua = false;
    // módulo dos satélites com a Lua como única fonte: um pixel do mapa, na célula que contém a Lua
    const A = useAtmosphere(true);
    const dir = ml.dir, sinEl = v3.dot(dir, F0.upG), hx = -v3.dot(dir, F0.east), hy = v3.dot(dir, F0.north), hl = Math.hypot(hx, hy);
    const fr = Math.min(Math.acos(sinEl) / (0.5 * Math.PI), 0.999);
    const cx = Math.min(Math.floor((0.5 + 0.5 * fr * (hl > 1e-6 ? hx / hl : 0)) * 32), 31), cy = Math.min(Math.floor((0.5 + 0.5 * fr * (hl > 1e-6 ? hy / hl : 0)) * 32), 31);
    mapa.fill(0);
    const k = ((cy * 8 + 3) * 256 + cx * 8 + 3) * 4, cor = [1.06, 1.0, 0.92];
    for (let c = 0; c < 3; c++) mapa[k + c] = F0.Esun[c] * cor[c] * FONTE * 1e12;
    gl.activeTexture(gl.TEXTURE14); gl.bindTexture(gl.TEXTURE_2D, satMap.tex);
    gl.texSubImage2D(gl.TEXTURE_2D, 0, 0, 0, 256, 256, gl.RGBA, gl.FLOAT, mapa);
    gl.generateMipmap(gl.TEXTURE_2D);
    gl.disable(gl.BLEND); gl.bindVertexArray(null); gl.bindBuffer(gl.ARRAY_BUFFER, quad);
    glowPass(A);
    gl.bindFramebuffer(gl.FRAMEBUFFER, satGlow.fb);
    gl.readBuffer(gl.COLOR_ATTACHMENT0); gl.readPixels(0, 0, 48, 48, gl.RGBA, gl.FLOAT, gpx);
    dirs.forEach(d => { d.modulo = lerModulo(d.el, d.az) * ml.rel / FONTE; });
    // centro da célula usada como direção da fonte
    const pcx = (cx + 0.5) / 16 - 1, pcy = (cy + 0.5) / 16 - 1, zc = Math.hypot(pcx, pcy) * 90;
    out.push({ ms, sol: +sunElevAt(ms, SITE.lat, SITE.lon).toFixed(1), lua_el: +lua.el.toFixed(2), lua_az: +lua.az.toFixed(2), fase: +ml.phase.toFixed(2), rel: ml.rel,
      celula_el: +(90 - zc).toFixed(2), tauR: Array.from(A.tau.R), tauM: Array.from(A.tau.M), tauE: Array.from(A.tau.E),
      direcoes: dirs.map(d => ({ el: d.el, az: d.az, rho: d.rho, completo: +(d.completo_com - d.completo_sem).toFixed(2), fundo_sem_lua: +d.completo_sem.toFixed(1), modulo: +d.modulo.toFixed(2) })) });
  }
  moonLight = luaOriginal; glow.key = ""; ui.layers.value = "2000";
  return JSON.stringify(out);
})()
