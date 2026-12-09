/* =============================================================================
 * video.js — records the MP4 STRAIGHT FROM THE INTERFACE, as in the lower-thirds generator ("Gerador de Lowers"):
 * WebCodecs (Chrome/Edge VideoEncoder) + mp4-muxer (included in js/vendor).
 *
 *   GPU ('prefer-hardware') → the browser uses the graphics card's encoder:
 *                             NVENC (NVIDIA), AMF (AMD) or Quick Sync (Intel).
 *   CPU ('prefer-software') → the browser's software encoder.
 *
 * Formats tried, in this order:
 *   MP4  : H.265 10-bit (Main10) → H.265 8-bit → H.264
 *   WebM : AV1 10-bit → AV1 8-bit → VP9 10-bit (profile 2) → VP9 8-bit  (smaller files)
 * What was actually used shows in the status (depends on the browser, card and driver;
 * the browser has no software H.265, so MP4 on the CPU records in H.264).
 * Output: only Full HD or 4K, always 60 fps. Bit rate: YouTube default at 60 fps (40 Mbps in 4K, 12 in Full HD).
 *
 * opts.prepare(onStatus, cancelled), optional, runs after the file picker and before the 1st frame.
 *
 * Each frame is renderFrame(f/60): deterministic timeline, no dropped frames,
 * even on a slow machine. The file is written to disk while recording
 * (showSaveFilePicker), without holding the whole video in memory.
 * ========================================================================== */
window.OX = window.OX || {};

OX.VideoExport = (function () {
  const CANDS = {
    mp4: [
      { kind: 'hevc', bits: 10, label: 'H.265 10 bits', codecs: ['hvc1.2.4.L156.B0', 'hvc1.2.4.L153.B0', 'hvc1.2.4.L150.B0', 'hvc1.2.4.L123.B0'] },
      { kind: 'hevc', bits: 8, label: 'H.265 8 bits', codecs: ['hvc1.1.6.L156.B0', 'hvc1.1.6.L153.B0', 'hvc1.1.6.L150.B0', 'hvc1.1.6.L123.B0'] },
      { kind: 'avc', bits: 8, label: 'H.264', codecs: ['avc1.640034', 'avc1.640033', 'avc1.640032', 'avc1.64002A'] },
    ],
    webm: [
      { kind: 'av1', bits: 10, label: 'AV1 10 bits', codecs: ['av01.0.13M.10', 'av01.0.12M.10', 'av01.0.09M.10'] },
      { kind: 'av1', bits: 8, label: 'AV1 8 bits', codecs: ['av01.0.13M.08', 'av01.0.12M.08', 'av01.0.09M.08'] },
      { kind: 'vp9', bits: 10, label: 'VP9 10 bits', codecs: ['vp09.02.51.10', 'vp09.02.50.10', 'vp09.02.41.10'] },
      { kind: 'vp9', bits: 8, label: 'VP9 8 bits', codecs: ['vp09.00.51.08', 'vp09.00.50.08', 'vp09.00.41.08'] },
    ],
  };

  // Opens the encoder for real and encodes one frame: Chrome sometimes says it accepts the configuration
  // and then fails to create the hardware encoder ("Encoder creation error").
  async function opens(cfg) {
    return new Promise((resolve) => {
      let out = 0, done = false;
      const fin = (ok) => { if (done) return; done = true; try { enc.close(); } catch (e) { /* already closed */ } resolve(ok); };
      const enc = new VideoEncoder({ output: () => { out++; }, error: () => fin(false) });
      try {
        enc.configure(cfg);
        const cv = new OffscreenCanvas(cfg.width, cfg.height);
        cv.getContext('2d').fillRect(0, 0, 8, 8);
        const f = new VideoFrame(cv, { timestamp: 0 });
        enc.encode(f, { keyFrame: true }); f.close();
        enc.flush().then(() => fin(out > 0)).catch(() => fin(false));
      } catch (e) { fin(false); }
      setTimeout(() => fin(false), 5000);
    });
  }
  // The requested parameters are followed strictly (resolution, 60 fps, GPU or CPU): nothing is swapped on its own.
  async function pick(w, h, bitrate, fps, accel, format) {
    for (const c of CANDS[format || 'mp4']) {
      for (const codec of c.codecs) {
        const cfg = { codec, width: w, height: h, bitrate, framerate: fps, hardwareAcceleration: accel, bitrateMode: 'variable', latencyMode: 'quality' };
        if (c.kind === 'hevc') cfg.hevc = { format: 'hevc' }; else if (c.kind === 'avc') cfg.avc = { format: 'avc' };
        try {
          const s = await VideoEncoder.isConfigSupported(cfg);
          if (!s.supported) continue;
          const conf = s.config || cfg;
          if (accel === 'prefer-hardware' && !(await opens(conf))) continue;
          return { cfg: conf, kind: c.kind, label: c.label, bits: c.bits };
        } catch (e) { /* codec string unknown to this browser: try the next one */ }
      }
    }
    return null;
  }

  // Bit rate: YouTube recommendation for 60 fps (SDR), by frame height.
  function youtubeMbps(h) { return h >= 2160 ? 40 : 12; } // 4K60 : Full HD 60
  const QUAL = { youtube: 1, alta: 1.5, leve: 0.6 };
  function bitrateFor(w, h, q) { return Math.round(youtubeMbps(h) * (QUAL[q] || 1) * 1e6); }

  const wait = (ms) => new Promise((r) => setTimeout(r, ms)); // never requestAnimationFrame (see the generator's MANUAL, Section 13)

  /* opts: {api, accel, quality, from, to, onStatus(text, fraction|undefined), cancelled()} */
  async function run(opts) {
    const api = opts.api;
    if (!('VideoEncoder' in window) || !window.Mp4Muxer) throw new Error('Este navegador não grava vídeo pela interface. Use o Chrome ou o Edge atualizados.');
    if (api.getOptions && api.getOptions().transparent) throw new Error('Vídeo MP4 não guarda fundo transparente. Desligue "Fundo transparente" ou use a Sequência PNG.');
    const [w, h] = api.getResolution();
    const fps = api.fps;
    const bitrate = bitrateFor(w, h, opts.quality);
    let accel = opts.accel;
    const format = opts.format === 'webm' ? 'webm' : 'mp4';
    let choice = await pick(w, h, bitrate, fps, accel, format);
    // GPU refused: recording stops (it does not switch to the CPU or change the frame rate on its own)
    if (!choice && accel === 'prefer-hardware') throw new Error(`A GPU não aceitou gravar ${w}×${h} a ${fps} fps neste navegador. O Chrome e o Edge no Windows só oferecem codificação por hardware acima de Full HD até 30 fps. Escolha "CPU" em Codificador, ou use o renderizador em lote (NVENC pelo ffmpeg).`);
    if (format === 'webm' && !window.WebMMuxer) throw new Error('Componente de WebM não carregado (js/vendor/webm-muxer).');
    if (!choice) throw new Error(`Nenhum codificador aceitou ${w}×${h} a 60 fps neste navegador. Tente Full HD.`);
    const where = accel === 'prefer-hardware' ? 'GPU' : 'CPU';
    const desc = `${choice.label} · ${where} · ${Math.round(bitrate / 1e6)} Mbps`;

    // destination: file on disk (streaming) or memory + download
    const ext = format === 'webm' ? 'webm' : 'mp4';
    const mime = format === 'webm' ? 'video/webm' : 'video/mp4';
    const name = `${api.fileBase || 'animacao'}_${h >= 2160 ? '4k' : 'fullhd'}_60fps_${{ hevc: 'h265', avc: 'h264', av1: 'av1', vp9: 'vp9' }[choice.kind]}.${ext}`;
    const M = format === 'webm' ? window.WebMMuxer : window.Mp4Muxer;
    let fileStream = null, target, fastStart;
    if (window.showSaveFilePicker) {
      const handle = await window.showSaveFilePicker({ suggestedName: name, types: [{ description: format === 'webm' ? 'Vídeo WebM' : 'Vídeo MP4', accept: { [mime]: ['.' + ext] } }] });
      fileStream = await handle.createWritable();
      target = new M.FileSystemWritableFileStreamTarget(fileStream);
      fastStart = false;
    } else {
      target = new M.ArrayBufferTarget();
      fastStart = 'in-memory';
    }
    const muxer = format === 'webm'
      ? new WebMMuxer.Muxer({ target, firstTimestampBehavior: 'offset', video: { codec: choice.kind === 'av1' ? 'V_AV1' : 'V_VP9', width: w, height: h, frameRate: fps } })
      : new Mp4Muxer.Muxer({ target, fastStart, firstTimestampBehavior: 'offset', video: { codec: choice.kind, width: w, height: h, frameRate: fps } });
    let encErr = null;
    // H.264: fixes the AMD "extended" SAR before muxing (see sar-h264.js, taken from the lower-thirds generator).
    const onChunk = (chunk, meta) => {
      if (choice.kind === 'avc' && OX.SarH264) {
        const d = meta && meta.decoderConfig && meta.decoderConfig.description;
        if (d) {
          const fd = OX.SarH264.fixAvcCDescription(d);
          if (fd) meta = Object.assign({}, meta, { decoderConfig: Object.assign({}, meta.decoderConfig, { description: fd }) });
        }
        if (chunk.type === 'key') {
          const data = new Uint8Array(chunk.byteLength); chunk.copyTo(data);
          const fx = OX.SarH264.fixInBandSps(data);
          if (fx) { muxer.addVideoChunkRaw(fx, chunk.type, chunk.timestamp, chunk.duration, meta); return; }
        }
      }
      muxer.addVideoChunk(chunk, meta);
    };
    const enc = new VideoEncoder({ output: onChunk, error: (e) => { encErr = e; } });
    enc.configure(choice.cfg);

    // optional animation preparation (e.g. measuring the exposure of the whole video), after the file is chosen:
    // the file picker must open right after the click, before any slow work
    if (opts.prepare) {
      try { await opts.prepare(opts.onStatus, opts.cancelled); }
      catch (e) { try { enc.close(); } catch (e2) { /* already closed */ } if (fileStream) await fileStream.abort().catch(() => {}); throw e; }
      if (opts.cancelled()) { try { enc.close(); } catch (e) { /* already closed */ } if (fileStream) await fileStream.abort().catch(() => {}); return { cancelled: true }; }
    }
    const f0 = Math.round(opts.from * fps), f1 = Math.round(opts.to * fps);
    const n = f1 - f0 + 1;
    const t0 = performance.now();
    let cancelled = false;
    try {
      for (let f = f0; f <= f1; f++) {
        if (opts.cancelled()) { cancelled = true; break; }
        if (encErr) throw encErr;
        const canvas = api.renderComposite(f / fps);
        const frame = new VideoFrame(canvas, { timestamp: Math.round((f - f0) * 1e6 / fps), duration: Math.round(1e6 / fps) });
        enc.encode(frame, { keyFrame: (f - f0) % (fps * 2) === 0 });
        frame.close();
        while (enc.encodeQueueSize > 4) { await wait(2); if (encErr) throw encErr; }
        const i = f - f0 + 1;
        const el = (performance.now() - t0) / 1000;
        const rest = el / i * (n - i);
        opts.onStatus(`Gravando ${i} / ${n} quadros · faltam ~${rest < 90 ? Math.ceil(rest) + ' s' : Math.ceil(rest / 60) + ' min'} · ${desc}`, i / n);
        await wait(0); // lets the interface update the bar
      }
      if (cancelled) {
        try { enc.close(); } catch (e) { /* already closed */ }
        if (fileStream) await fileStream.abort().catch(() => {});
        return { cancelled: true };
      }
      opts.onStatus(`Finalizando o arquivo… · ${desc}`, undefined);
      await enc.flush();
      if (encErr) throw encErr;
      enc.close();
      muxer.finalize();
      if (fileStream) await fileStream.close();
      else {
        const url = URL.createObjectURL(new Blob([target.buffer], { type: mime }));
        const a = document.createElement('a'); a.href = url; a.download = name; document.body.appendChild(a); a.click(); a.remove();
        setTimeout(() => URL.revokeObjectURL(url), 5000);
      }
      const secs = (performance.now() - t0) / 1000;
      return { cancelled: false, desc, frames: n, secs, choice };
    } catch (e) {
      try { enc.close(); } catch (e2) { /* already closed */ }
      if (fileStream) await fileStream.abort().catch(() => {});
      throw e;
    }
  }

  return { run, pick, bitrateFor, youtubeMbps };
})();
