/* =============================================================================
 * interface.js — video sequence panel (taken from the animation engine, as in
 * Voyager): timeline, scene durations, export from the interface, PNG of the
 * frame and the batch-render command. Only calls the API (window.OXAPI).
 * The free-simulation controls (orbit and ground) live in Starmind.html.
 * ========================================================================== */
window.OX = window.OX || {};

OX.UI = function (api, opts) {
  const $ = (id) => document.getElementById(id);
  const tl = () => api.timeline;
  const fps = api.fps;
  const fmt = (t) => {
    const m = Math.floor(t / 60), s = t - m * 60;
    return `${String(m).padStart(2, '0')}:${s.toFixed(2).padStart(5, '0')}`;
  };

  // ----- transport -------------------------------------------------------------
  const scrub = $('scrub');
  const playBtn = $('btnPlay');
  function buildMarkers() {
    const box = $('marcas'); box.innerHTML = '';
    const T = tl();
    T.scenes.forEach((s, i) => {
      const d = document.createElement('button');
      d.className = 'marca';
      d.style.left = (100 * T.starts[i] / T.total) + '%';
      d.style.width = (100 * s.duration / T.total) + '%';
      d.title = `${i + 1}. ${s.title}`;
      d.textContent = i + 1;
      d.onclick = () => { api.pause(); api.renderFrame(T.starts[i]); };
      box.appendChild(d);
    });
    scrub.max = T.total;
  }
  scrub.step = 1 / fps;
  scrub.addEventListener('input', () => { api.pause(); api.renderFrame(parseFloat(scrub.value)); });
  playBtn.onclick = () => (playBtnState ? api.pause() : api.play());
  $('btnInicio').onclick = () => { api.pause(); api.restart(); };
  $('btnAnt').onclick = () => { const T = tl(); const a = T.at(api.time - 0.05); api.pause(); api.renderFrame(T.starts[Math.max(0, a.index - (api.time - T.starts[a.index] < 0.5 ? 1 : 0))]); };
  $('btnProx').onclick = () => { const T = tl(); const a = T.at(api.time); api.pause(); api.renderFrame(T.starts[Math.min(T.scenes.length - 1, a.index + 1)]); };
  $('velocidade').onchange = (e) => { opts.speed = parseFloat(e.target.value); };
  $('frameIr').onchange = (e) => { api.pause(); api.renderFrame(parseInt(e.target.value, 10) / fps); };

  let playBtnState = false;
  const ui = {
    sync(t) {
      scrub.value = t;
      const f = Math.round(t * fps);
      $('tempo').textContent = `${fmt(t)}  ·  quadro ${f} / ${Math.round(tl().total * fps)}  ·  ${fps} fps`;
      if (document.activeElement !== $('frameIr')) $('frameIr').value = f;
      const a = tl().at(t);
      $('cenaAtual').textContent = `Cena ${a.n} — ${tl().scenes[a.index].title}`;
      document.querySelectorAll('.marca').forEach((m, i) => m.classList.toggle('ativa', i === a.index));
    },
    syncPlay(p) { playBtnState = p; playBtn.textContent = p ? '❚❚' : '▶'; playBtn.title = p ? 'Pausar (espaço)' : 'Reproduzir (espaço)'; },
    rebuild() { buildMarkers(); buildDurations(); },
  };

  // ----- video sequence ----------------------------------------------------------
  const toggles = [['optCaptions', 'captions'], ['optLoop', 'loop']];
  for (const [id, key] of toggles) {
    const el = $(id); el.checked = !!opts[key];
    el.onchange = () => api.setOptions({ [key]: el.checked });
  }
  // Only Full HD and 4K, both at 60 fps. Always opens in 4K.
  const resSel = $('resolucao');
  const [rw, rh] = api.getResolution();
  resSel.value = `${rw}x${rh}`;
  resSel.onchange = () => { const [w, h] = resSel.value.split('x').map(Number); api.setResolution(w, h); };
  $('previa').value = String(opts.preview);
  $('previa').onchange = () => api.setOptions({ preview: parseFloat($('previa').value) });

  function buildDurations() {
    const box = $('duracoes'); box.innerHTML = '';
    // all scenes of the script; duration 0 = out of the sequence
    (tl().all || tl().scenes).forEach((s, i) => {
      const row = document.createElement('label');
      row.className = 'linha-cena' + (s.duration > 0 ? '' : ' fora');
      row.title = s.duration > 0 ? '' : 'Fora da sequência (duração 0)';
      row.innerHTML = `<span>${i + 1}. ${s.title}</span><input type="number" min="0" max="120" step="0.5" value="${s.duration}" data-i="${i}"> s`;
      box.appendChild(row);
    });
  }
  $('aplicarDuracoes').onclick = () => {
    // 0 (or empty) removes the scene from the sequence; above zero, minimum of 6 s
    const v = [...document.querySelectorAll('#duracoes input')].map((el) => { const d = parseFloat(el.value) || 0; return d <= 0 ? 0 : Math.max(6, d); });
    if (!v.some((d) => d > 0)) { alert('Pelo menos uma cena precisa ter duração maior que zero.'); buildDurations(); return; }
    api.setDurations(v);
    buildMarkers(); buildDurations();
    $('seqAte').value = String(+tl().total.toFixed(2));
    videoCmd();
  };

  // ----- export --------------------------------------------------------------
  let ocupado = false;
  $('btnPng').onclick = async () => {
    if (ocupado) return;
    ocupado = true; $('btnPng').disabled = true;
    try {
      const f = Math.round(api.time * fps);
      const a = document.createElement('a');
      a.href = await api.captureFrame(f / fps);
      a.download = `${api.fileBase}_quadro_${String(f).padStart(5, '0')}.png`;
      a.click();
    } finally { ocupado = false; $('btnPng').disabled = false; }
  };
  $('seqDe').value = '0';
  $('seqAte').value = String(+tl().total.toFixed(2));

  // ----- video straight from the interface (WebCodecs), with progress bar -------
  const store = { get: (k) => { try { return localStorage.getItem(k); } catch (e) { return null; } },
    set: (k, v) => { try { localStorage.setItem(k, v); } catch (e) { /* no storage */ } } };
  ['vidFormato', 'vidAccel', 'vidQualidade'].forEach((id) => {
    const v = store.get('starmind.' + id);
    if (v && [...$(id).options].some((o) => o.value === v)) $(id).value = v;
    $(id).addEventListener('change', () => store.set('starmind.' + id, $(id).value)); // choice is saved on this machine
  });
  let vidCancel = false;
  $('btnVideo').onclick = async () => {
    if (ocupado) return;
    ocupado = true; vidCancel = false;
    const st = $('vidStatus'), bar = $('vidBarra'), pct = $('vidPct');
    st.className = 'nota';
    $('btnVideo').disabled = true; $('btnVideoCancelar').disabled = false;
    $('vidProgresso').hidden = false; bar.style.width = '0%'; pct.textContent = 'Preparando…';
    document.body.classList.add('gravando');
    api.beginExport();                         // enters the video sequence and locks the preview
    const trecho = $('vidSoTrecho').checked;
    const from = trecho ? Math.max(0, parseFloat($('seqDe').value) || 0) : 0;
    const to = trecho ? Math.min(tl().total, parseFloat($('seqAte').value) || tl().total) : tl().total;
    try {
      const r = await OX.VideoExport.run({
        api, format: $('vidFormato').value, accel: $('vidAccel').value, quality: $('vidQualidade').value, from, to,
        // exposure measurement and counts: after the file picker, before the first frame
        prepare: (onStatus, cancelled) => api.prepare(onStatus, cancelled),
        cancelled: () => vidCancel,
        onStatus: (txt, frac) => {
          if (frac !== undefined) { bar.style.width = (frac * 100).toFixed(1) + '%'; pct.textContent = `${Math.floor(frac * 100)}%`; }
          st.textContent = txt;
        },
      });
      if (r.cancelled) { st.textContent = 'Gravação cancelada. O arquivo incompleto foi descartado.'; pct.textContent = ''; }
      else {
        bar.style.width = '100%'; pct.textContent = '100%';
        const m = Math.floor(r.secs / 60), s2 = Math.round(r.secs % 60);
        st.className = 'nota ok';
        st.textContent = `Vídeo gravado: ${r.frames} quadros em ${m ? m + ' min ' : ''}${s2} s · ${r.desc}.` +
          (r.choice.bits < 10 ? ' Esta combinação de navegador e placa não ofereceu 10 bits neste formato; para 10 bits garantidos use a renderização em lote (abaixo).' : '');
      }
    } catch (e) {
      console.error(e);
      st.className = 'nota erro';
      st.textContent = e && e.name === 'AbortError' ? 'Gravação cancelada antes de começar.' : 'Não foi possível gravar: ' + (e && e.message ? e.message : e);
      pct.textContent = '';
    }
    document.body.classList.remove('gravando');
    $('btnVideo').disabled = false; $('btnVideoCancelar').disabled = true;
    ocupado = false;
    api.endExport();
  };
  $('btnVideoCancelar').onclick = () => { vidCancel = true; };

  // ----- H.265 10-bit video: builds the render.mjs command ---------------------
  function videoCmd() {
    const [w, h] = api.getResolution();
    const cod = $('vidCod').value, rnd = $('vidRender').value, q = $('vidQual').value;
    const fmtV = $('vidLoteFormato').value;
    const mitig = api.fileBase.includes('mitigado');
    const nome = `${api.fileBase}_${h >= 2160 ? '4k' : 'fullhd'}_60fps${$('vidSemTextos').checked ? '_sem-legendas' : ''}_${cod}.${fmtV}`;
    const p = ['node render.mjs', `--res ${h >= 2160 ? '4k' : 'fullhd'}`, `--video "..\\${nome}"`, `--codificador ${cod}`];
    if (fmtV === 'webm') p.push('--formato webm');
    if (rnd !== 'gpu') p.push('--render cpu');
    if (q && q !== 'youtube') p.push(`--qualidade ${q}`);
    if ($('vidSemTextos').checked) p.push('--sem-textos');
    if (mitig) p.push('--mitig');
    if (api.air === 'limpo') p.push('--ar limpo');
    if ($('vidTrecho').checked) p.push(`--de ${parseFloat($('seqDe').value) || 0}`, `--ate ${parseFloat($('seqAte').value) || tl().total}`);
    $('vidCmd').value = p.join(' ');
    const av = [];
    if (cod !== 'cpu' && w > 4096) av.push('Os codificadores de GPU aceitam até 4096 px de largura em HEVC.');
    if (fmtV === 'webm') av.push(cod === 'cpu' ? 'WebM pela CPU: VP9 10 bits (libvpx), bem mais lento que a GPU.' : cod === 'gpu' ? 'WebM pela GPU NVIDIA: AV1 10 bits (precisa de RTX 40 ou mais nova).' : 'WebM pela GPU AMD: AV1 10 bits (precisa de RX 7000 ou mais nova).');
    if (cod === 'amd') av.push('AMD: precisa de driver Adrenalin atualizado e de um ffmpeg com AMF (ex.: build "full" do gyan.dev).');
    if (rnd === 'cpu') av.push('Imagem 3D pela CPU: use só se o computador não tiver placa de vídeo.');
    av.push('O formato de saída, o brilho dos satélites e o ar vêm do painel; durações alteradas aqui não passam para o lote.');
    $('vidAviso').textContent = av.join(' ');
  }
  ['vidLoteFormato', 'vidCod', 'vidRender', 'vidQual', 'vidSemTextos', 'vidTrecho', 'seqDe', 'seqAte', 'resolucao', 'mitig', 'ar'].forEach((id) => $(id).addEventListener('change', () => setTimeout(videoCmd, 0)));
  $('btnCopiarCmd').onclick = async () => {
    videoCmd();
    const el = $('vidCmd');
    try { await navigator.clipboard.writeText(el.value); $('btnCopiarCmd').textContent = 'Copiado'; }
    catch (e) { el.focus(); el.select(); $('btnCopiarCmd').textContent = 'Selecionado — Ctrl+C'; }
    setTimeout(() => { $('btnCopiarCmd').textContent = 'Copiar comando'; }, 1800);
  };
  videoCmd();

  // ----- keyboard ---------------------------------------------------------------
  $('btnPainel').onclick = () => document.body.classList.toggle('painel-aberto');
  window.addEventListener('keydown', (e) => {
    if (e.target.tagName === 'INPUT' || e.target.tagName === 'SELECT' || e.target.tagName === 'TEXTAREA') return;
    if (document.body.classList.contains('gravando')) return; // does not touch the timeline while recording
    if (e.code === 'KeyH') document.body.classList.toggle('limpo');
    else if (e.code === 'KeyP') document.body.classList.toggle('painel-aberto');
    if (!api.isVideo()) return;                // the shortcuts below belong to the video sequence
    const step = e.shiftKey ? 1 : 1 / fps;
    if (e.code === 'Space') { e.preventDefault(); playBtnState ? api.pause() : api.play(); }
    else if (e.code === 'ArrowRight') { api.pause(); api.renderFrame(api.time + step); }
    else if (e.code === 'ArrowLeft') { api.pause(); api.renderFrame(api.time - step); }
    else if (e.code === 'Home') { api.pause(); api.restart(); }
  });

  buildMarkers(); buildDurations();
  return ui;
};
