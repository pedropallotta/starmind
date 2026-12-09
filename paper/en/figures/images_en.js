// Sky images for the English version of the paper: same scenes as the video, 1920 x 1080, without captions,
// with the azimuth scale and the camera direction in English. window.__FIGS = [[name, scene title, fraction, withScale, K], ...]
// K (optional) enlarges the azimuth scale K times and removes the camera direction from the corner, for small printed images.
(async () => {
  const wait = ms => new Promise(r => setTimeout(r, ms));
  const api = window.OXAPI;
  ui.mode.value = "video"; ui.mode.onchange();
  await wait(500);
  api.setResolution(1920, 1080);
  await api.prepare(() => {}, () => false);
  vopts.captions = false;
  await document.fonts.ready;
  const W = 1920, H = 1080, ar = W / H;
  const C8 = ["N", "NE", "E", "SE", "S", "SW", "W", "NW"];
  const R16 = ["N", "NNE", "NE", "ENE", "E", "ESE", "SE", "SSE", "S", "SSW", "SW", "WSW", "W", "WNW", "NW", "NNW"];
  const r16 = az => R16[Math.round(((az % 360) + 360) % 360 / 22.5) % 16];
  const FT = CAP.T, FS = 0.92;
  function proj(F, azDeg, elDeg, rad) {
    const A = azDeg * D2R, el = elDeg * D2R;
    const d = v3.add(v3.mul(v3.add(v3.mul(F.north, Math.cos(A)), v3.mul(F.east, Math.sin(A))), Math.cos(el)), v3.mul(F.upG, Math.sin(el)));
    const cx = v3.dot(d, F.right), cy = v3.dot(d, F.camUp), cz = v3.dot(d, F.fwd);
    let nx, ny;
    if (F.fisheye) {
      const th = Math.acos(Math.max(-1, Math.min(1, cz))), fr = th / (Math.PI / 2) * 0.93 * (rad || 1), ph = Math.atan2(cy, cx);
      nx = fr * Math.cos(ph) / ar; ny = fr * Math.sin(ph);
    } else {
      if (cz <= 1e-3) return null;
      const tanH = Math.tan(fov / 2);
      nx = cx / cz / (tanH * ar); ny = cy / cz / tanH;
    }
    return [(nx * 0.5 + 0.5) * W, (0.5 - ny * 0.5) * H];
  }
  function txt(c, s, x, y, font, fill, align) {
    c.font = font; c.textAlign = align || "center"; c.textBaseline = "middle";
    c.lineWidth = 5; c.strokeStyle = "rgba(0,0,0,0.85)"; c.lineJoin = "round"; c.strokeText(s, x, y);
    c.fillStyle = fill; c.fillText(s, x, y);
  }
  function overlay(c, F, K) {
    K = K || 1;
    const azC = ((gAz / D2R) % 360 + 360) % 360;
    c.save();
    if (F.fisheye) {
      c.save(); c.translate(W / 2, H / 2); c.scale(FS, FS); c.translate(-W / 2, -H / 2);
      for (let a = 0; a < 360; a += 5) {
        const p0 = proj(F, a, 0, 1.0), p1 = proj(F, a, 0, a % 45 === 0 ? 1.035 : a % 15 === 0 ? 1.025 : 1.015);
        c.strokeStyle = "rgba(255,255,255," + (a % 15 === 0 ? 0.9 : 0.5) + ")"; c.lineWidth = a % 45 === 0 ? 3 : 1.5;
        c.beginPath(); c.moveTo(p0[0], p0[1]); c.lineTo(p1[0], p1[1]); c.stroke();
      }
      for (let k = 0; k < 8; k++) {
        const p = proj(F, k * 45, 0, 1.085);
        txt(c, C8[k], p[0], p[1], `700 ${k % 2 ? 24 : 30}px ${FT}`, k === 0 ? "#ff8a5c" : "#ffffff");
      }
      c.restore();
    } else {
      const a0 = Math.floor(azC - 90), a1 = Math.ceil(azC + 90);
      c.strokeStyle = "rgba(255,255,255,0.35)"; c.lineWidth = 1.5; c.beginPath();
      let started = false;
      for (let a = a0; a <= a1; a++) { const p = proj(F, a, 0); if (!p || p[0] < -50 || p[0] > W + 50) continue; if (!started) { c.moveTo(p[0], p[1]); started = true; } else c.lineTo(p[0], p[1]); }
      c.stroke();
      for (let a = Math.ceil(a0 / 5) * 5; a <= a1; a += 5) {
        const p = proj(F, a, 0); if (!p || p[0] < 30 || p[0] > W - 30) continue;
        const an = ((a % 360) + 360) % 360, card = an % 45 === 0, maj = an % 15 === 0;
        c.strokeStyle = "rgba(255,255,255," + (maj ? 0.95 : 0.55) + ")"; c.lineWidth = card ? 3 : 1.5;
        c.beginPath(); c.moveTo(p[0], p[1]); c.lineTo(p[0], p[1] + K * (card ? 22 : maj ? 15 : 8)); c.stroke();
        if (card) {
          txt(c, C8[an / 45], p[0], p[1] + 48 * K, `700 ${Math.round(34 * K)}px ${FT}`, an === 0 ? "#ff8a5c" : "#ffffff");
          if (K === 1) txt(c, an + "°", p[0], p[1] + 82, `500 20px ${FT}`, "rgba(255,255,255,0.85)");
        } else if (maj && (K === 1 || an % 30 === 0)) txt(c, an + "°", p[0], p[1] + 38 * K, `500 ${Math.round(22 * K)}px ${FT}`, "rgba(255,255,255,0.9)");
      }
    }
    const l1 = F.fisheye ? "All sky (180°)" : `Azimuth ${Math.round(azC)}° (${r16(azC)})`;
    const l2 = F.fisheye ? `Top of image: ${Math.round(azC)}° (${r16(azC)})` : `Elevation ${Math.round(gEl / D2R)}° · Field ${Math.round(fov / D2R)}°`;
    if (K === 1 || F.fisheye) {
      txt(c, l1, W - 44, 52, `700 28px ${FT}`, "#ffffff", "right");
      txt(c, l2, W - 44, 90, `400 23px ${FT}`, "rgba(255,255,255,0.92)", "right");
    }
    c.restore();
  }
  const out = {}, info = {};
  for (const [nome, titulo, f, comEscala, K] of window.__FIGS) {
    const kk = api.timeline.scenes.findIndex(s => s.title === titulo);
    if (kk < 0) throw new Error("cena não encontrada: " + titulo);
    const t = api.timeline.starts[kk] + api.timeline.scenes[kk].duration * f;
    const src = api.renderComposite(t);
    const cv = document.createElement("canvas"); cv.width = W; cv.height = H;
    const cx = cv.getContext("2d");
    const F = frameState(simTime);
    if (F.fisheye) { cx.fillStyle = "#000"; cx.fillRect(0, 0, W, H); cx.drawImage(src, W * (1 - FS) / 2, H * (1 - FS) / 2, W * FS, H * FS); }
    else cx.drawImage(src, 0, 0);
    if (F.ground && comEscala) overlay(cx, F, K);
    out["__img:" + nome + ".jpg"] = cv.toDataURL("image/jpeg", 0.9);
    info[nome] = { local: new Date(simTime - 3 * 3600e3).toISOString().slice(0, 16), az: +(gAz / D2R).toFixed(1), el: +(gEl / D2R).toFixed(1), fov: +(fov / D2R).toFixed(1), fisheye: !!F.fisheye, horizonte_y: F.fisheye ? null : Math.round((proj(F, gAz / D2R, 0) || [0, H])[1]) };
  }
  out.info = info;
  return JSON.stringify(out);
})()
