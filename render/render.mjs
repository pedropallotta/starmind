// =============================================================================
// render.mjs — renders the animation frame by frame (deterministic, 60 fps)
// and produces a VIDEO directly (via ffmpeg) and/or a PNG sequence.
//
//   cd "Starmind/render"
//   npm install                                   (once; installs only playwright-core)
//   node render.mjs --video ..\starmind_4k.mp4 --codificador gpu
//
// VIDEO (H.265 / HEVC 10-bit, 4:2:0, BT.709):
//   --video file.mp4         encodes directly, without writing PNGs to disk
//   --codificador gpu        NVIDIA NVENC (hevc_nvenc, main10)  — fast     (synonym: nvidia)
//   --codificador amd        AMD AMF (hevc_amf, main10)          — fast     (Radeon RX 5000 onwards, Windows)
//   --codificador cpu        libx265 (main10)                    — slower, slightly more efficient
//   --codificador apple      VideoToolbox (hevc_videotoolbox, main10) — Mac with Apple Silicon (default on macOS)
//   --formato mp4|webm       mp4 = H.265 10-bit · webm = AV1 10-bit (GPU) or VP9 10-bit (CPU), smaller files.
//                            (also inferred from the --video extension)
//   --qualidade youtube      bit-rate cap recommended by YouTube at 60 fps: 40 Mbps in 4K (default),
//              alta | leve   12 in Full HD · alta (high) = 1.5× · leve (light) = 0.6×
//   --bitrate N              cap in Mbps (overrides --qualidade); the average sits at ~85 % of the cap
//   --ffmpeg path            ffmpeg to use (default: "ffmpeg" on the PATH)
//   Frames go from memory straight to ffmpeg: no PNG is written (unless --png-tambem).
//
// PNG:
//   --saida folder           writes quadro_00000.png… (default when there is no --video)
//   --png-tambem             with --video, also writes the PNGs
//
// 3D RENDERING (independent of the encoding):
//   --render gpu             WebGL on the graphics card (default; ANGLE d3d11 on Windows, Metal on macOS)
//   --render cpu             software WebGL (SwiftShader): works without a GPU, much slower
//
// Others: --res 4k|fullhd (only these, always 60 fps)  --de s  --ate s (start, end)  --sem-textos (no captions)  --legendas pt|en (caption language; default pt)  --a-cada N (every Nth frame)
//         --mitig (satellites with Starlink-style brightness mitigation)  --ar tipico|limpo (aerosol, typical|clean; default: tipico)
// Before the first frame the page measures the exposure of the whole video and computes the caption counts;
// the counts of each scene are written to <video>_contagens.json.
//         --navegador chrome|msedge  --executavel path\to\chrome.exe  --refazer (redo PNGs)
// =============================================================================
import { chromium } from 'playwright-core';
import fs from 'node:fs';
import path from 'node:path';
import { spawn, spawnSync } from 'node:child_process';
import { fileURLToPath, pathToFileURL } from 'node:url';

const args = process.argv.slice(2);
const opt = (k, d) => { const i = args.indexOf('--' + k); return i >= 0 && i + 1 < args.length ? args[i + 1] : d; };
const has = (k) => args.includes('--' + k);
const fail = (msg) => { console.error('\nERRO: ' + msg); process.exit(1); };
const here = path.dirname(fileURLToPath(import.meta.url));
const html = path.resolve(here, '..', 'Starmind.html');

// ----- parallel: N browsers, each with a segment; the segments are joined without re-encoding ----------------
// Each frame is a function of time only, so the segments are independent. --paralelo N (with --video).
if (has('paralelo') && !process.env.STARMIND_TRECHO) {
  const N = Math.max(1, parseInt(opt('paralelo', '3'), 10));
  const out = opt('video');
  if (!out) fail('--paralelo exige --video arquivo.mp4');
  const outAbs = path.resolve(out);
  // script duration: opens the page once just to read it
  // same browser as the segments (on Windows, the installed Edge): without this Playwright looks for its own Chromium
  const exe0 = opt('executavel');
  const b0 = await chromium.launch({ headless: true, args: ['--ignore-gpu-blocklist', '--use-angle=' + (process.platform === 'darwin' ? 'metal' : 'd3d11')],
    ...(exe0 ? { executablePath: exe0 } : (process.platform === 'darwin' && !opt('navegador')) ? {} : { channel: opt('navegador', process.platform === 'win32' ? 'msedge' : 'chrome') }) });
  const p0 = await b0.newPage();
  await p0.goto(pathToFileURL(html).href + '?ui=0', { timeout: 900000 });
  await p0.waitForFunction(() => window.OXAPI && window.OXAPI.ready, null, { timeout: 900000 });
  const { duration, fps } = await p0.evaluate(() => ({ duration: OXAPI.duration, fps: OXAPI.fps }));
  await b0.close();
  const F0 = Math.round(parseFloat(opt('de', '0')) * fps);
  const F1 = Math.min(Math.round(parseFloat(opt('ate', String(duration))) * fps), Math.round(duration * fps));
  const total = F1 - F0 + 1;
  const per = Math.ceil(total / N);
  const base = args.filter((a, i) => !['--paralelo', '--video', '--de', '--ate'].includes(a) && !['--paralelo', '--video', '--de', '--ate'].includes(args[i - 1]));
  const parts = [], prog = new Array(N).fill(0), size = new Array(N).fill(0);
  const t0 = Date.now();
  const show = () => {
    const done = prog.reduce((a, b) => a + b, 0), el = (Date.now() - t0) / 1000;
    const eta = done > 0 ? Math.ceil(el / done * (total - done) / 60) : '?';
    process.stdout.write(`\r${N} navegadores · ${done}/${total} quadros · ${(done / el).toFixed(1)} quadros/s · faltam ~${eta} min   `);
  };
  const jobs = [];
  for (let k = 0; k < N; k++) {
    const a = F0 + k * per, b = Math.min(F1, F0 + (k + 1) * per - 1);
    if (a > b) break;
    size[k] = b - a + 1;
    const part = outAbs.replace(/\.[^.\\/]+$/, '') + `_trecho${k}.mp4`;
    parts.push(part);
    const cargs = [fileURLToPath(import.meta.url), ...base, '--video', part, '--de', String(a / fps), '--ate', String(b / fps)];
    jobs.push(new Promise((resolve) => {
      const c = spawn(process.execPath, cargs, { env: { ...process.env, STARMIND_TRECHO: String(k) }, stdio: ['ignore', 'pipe', 'pipe'] });
      let err = '';
      const onData = (d) => { const m = String(d).match(/quadro (\d+)\/(\d+)/g); if (m) { const last = m[m.length - 1].match(/quadro (\d+)/); prog[k] = Math.min(size[k], +last[1] - a + 1); show(); } };
      c.stdout.on('data', onData);
      c.stderr.on('data', (d) => { err += d; process.stderr.write(`[trecho ${k}] ` + d); });
      c.on('close', (code) => resolve({ k, code, err }));
    }));
  }
  console.log(`Paralelo: ${parts.length} trechos de ~${per} quadros (${total} no total)`);
  const res = await Promise.all(jobs);
  const bad = res.filter(r => r.code !== 0);
  if (bad.length) fail(`trecho(s) ${bad.map(r => r.k).join(', ')} terminaram com erro. Os trechos prontos ficam em ${path.dirname(outAbs)}.`);
  const list = outAbs.replace(/\.[^.\\/]+$/, '') + '_trechos.txt';
  fs.writeFileSync(list, parts.map(p => `file '${p.replace(/'/g, "'\\''")}'`).join('\n'));
  const cat = spawnSync(opt('ffmpeg', 'ffmpeg'), ['-hide_banner', '-loglevel', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', list, '-c', 'copy', '-movflags', '+faststart', outAbs], { encoding: 'utf8' });
  if (cat.status !== 0) fail('ffmpeg não juntou os trechos:\n' + cat.stderr);
  const cnt0 = parts[0].replace(/\.mp4$/, '_contagens.json');
  if (fs.existsSync(cnt0)) fs.renameSync(cnt0, outAbs.replace(/\.[^.\\/]+$/, '') + '_contagens.json');
  for (const p of parts) { fs.rmSync(p, { force: true }); fs.rmSync(p.replace(/\.mp4$/, '_contagens.json'), { force: true }); }
  fs.rmSync(list, { force: true });
  console.log(`\nVídeo pronto: ${outAbs} (${((Date.now() - t0) / 60000).toFixed(1)} min)`);
  process.exit(0);
}

// Only two output formats, both at 60 fps: Full HD and 4K.
const RES_OK = { '4k': '3840x2160', '3840x2160': '3840x2160', fullhd: '1920x1080', '1920x1080': '1920x1080',
  '4k-vertical': '2160x3840', '2160x3840': '2160x3840', 'fullhd-vertical': '1080x1920', '1080x1920': '1080x1920' };
const res = RES_OK[String(opt('res', '4k')).toLowerCase()];
if (!res) fail(`resolução inválida "${opt('res')}": use --res 4k (3840x2160), fullhd (1920x1080), 4k-vertical (2160x3840) ou fullhd-vertical (1080x1920). Sempre 60 fps.`);
const [RW, RH] = res.split('x').map(Number);
const every = parseInt(opt('a-cada', '1'), 10);
const transparent = false;   // Starmind has no transparent background
const renderMode = opt('render', 'gpu');
if (!['gpu', 'cpu'].includes(renderMode)) fail('--render deve ser gpu ou cpu');

// ----- video ----------------------------------------------------------------
let videoOut = opt('video');
let encoder = opt('codificador', process.platform === 'darwin' ? 'apple' : 'gpu');
if (encoder === 'nvidia') encoder = 'gpu';
if (!['gpu', 'amd', 'cpu', 'apple'].includes(encoder)) fail('--codificador deve ser gpu (NVIDIA), amd, apple ou cpu');
const ffmpegBin = opt('ffmpeg', 'ffmpeg');
const writePng = !videoOut || has('png-tambem');
const pngDir = path.resolve(opt('saida', path.resolve(here, '..', 'quadros')));
if (writePng) fs.mkdirSync(pngDir, { recursive: true });

// Video format: MP4 (H.265) or WebM (AV1 on the GPU, VP9 on the CPU) — from --formato or from the extension.
let format = opt('formato', videoOut && /\.webm$/i.test(videoOut) ? 'webm' : 'mp4');
if (!['mp4', 'webm'].includes(format)) fail('--formato deve ser mp4 ou webm');
// Bit rate: YouTube recommendation for 60 fps (SDR). --qualidade youtube|alta|leve, or --bitrate N (Mbps, cap).
const ytMbps = (h) => (Math.min(RW, h) >= 2160 ? 40 : 12); // 4K60 : Full HD 60 (landscape or portrait)
const qmul = { youtube: 1, alta: 1.5, leve: 0.6 }[opt('qualidade', 'youtube')];
if (qmul === undefined) fail('--qualidade deve ser youtube, alta ou leve (ou use --bitrate N)');
const maxMbps = parseFloat(opt('bitrate', String(ytMbps(RH) * qmul)));
const kb = (m) => Math.round(m * 1000) + 'k';
const RATE = { target: kb(maxMbps * 0.85), max: kb(maxMbps), buf: kb(maxMbps * 2) }; // average ~85 % of the cap

function encoderName() {
  if (transparent) return 'prores_ks';
  if (format === 'webm') return encoder === 'gpu' ? 'av1_nvenc' : encoder === 'amd' ? 'av1_amf' : 'libvpx-vp9';
  return encoder === 'gpu' ? 'hevc_nvenc' : encoder === 'amd' ? 'hevc_amf' : encoder === 'apple' ? 'hevc_videotoolbox' : 'libx265';
}

function ffmpegArgs(fps) {
  const input = ['-hide_banner', '-loglevel', 'error', '-stats', '-y', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'png', '-i', '-'];
  const color = ['-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv'];
  const toYuv = ['-vf', 'scale=out_color_matrix=bt709:out_range=tv'];
  const gop = ['-g', String(fps * 2)];
  const cap = ['-maxrate', RATE.max, '-bufsize', RATE.buf];
  const mp4 = ['-tag:v', 'hvc1', ...color, '-movflags', '+faststart', videoOut];
  const webm = [...color, videoOut];
  if (transparent) {
    return [...input, '-c:v', 'prores_ks', '-profile:v', '4444', '-pix_fmt', 'yuva444p10le', '-vendor', 'apl0', ...color, videoOut];
  }
  switch (encoderName()) {
    case 'hevc_nvenc': // target quality (cq) with bit-rate cap (YouTube)
      return [...input, ...toYuv, '-c:v', 'hevc_nvenc', '-preset', 'p7', '-tune', 'hq', '-profile:v', 'main10', '-pix_fmt', 'p010le',
        '-rc', 'vbr', '-cq', '19', '-b:v', RATE.target, ...cap, '-spatial-aq', '1', '-temporal-aq', '1', '-rc-lookahead', '32',
        '-bf', '3', '-b_ref_mode', 'middle', ...gop, ...mp4];
    case 'hevc_amf':
      return [...input, ...toYuv, '-c:v', 'hevc_amf', '-usage', 'transcoding', '-quality', 'quality', '-profile:v', 'main10', '-pix_fmt', 'p010le',
        '-rc', 'vbr_peak', '-b:v', RATE.target, ...cap, ...gop, ...mp4];
    case 'hevc_videotoolbox': // Apple hardware encoder; average rate ~85 % of the cap, no fallback to software
      return [...input, ...toYuv, '-c:v', 'hevc_videotoolbox', '-profile:v', 'main10', '-pix_fmt', 'p010le', '-allow_sw', '0',
        '-b:v', RATE.target, '-maxrate', RATE.max, ...gop, ...mp4];
    case 'libx265': // CRF with VBV (bit-rate cap)
      return [...input, ...toYuv, '-c:v', 'libx265', '-preset', opt('preset', 'slow'), '-crf', '18', ...cap, '-pix_fmt', 'yuv420p10le', '-profile:v', 'main10',
        '-x265-params', 'colorprim=bt709:transfer=bt709:colormatrix=bt709:log-level=error', ...gop, ...mp4];
    case 'av1_nvenc': // RTX 40 onwards
      return [...input, ...toYuv, '-c:v', 'av1_nvenc', '-preset', 'p7', '-tune', 'hq', '-pix_fmt', 'p010le',
        '-rc', 'vbr', '-cq', '30', '-b:v', RATE.target, ...cap, '-spatial-aq', '1', '-temporal-aq', '1', '-rc-lookahead', '32', ...gop, ...webm];
    case 'av1_amf': // RX 7000 onwards (the RX 9060 XT has it)
      return [...input, ...toYuv, '-c:v', 'av1_amf', '-usage', 'transcoding', '-quality', 'quality', '-pix_fmt', 'p010le',
        '-rc', 'vbr_peak', '-b:v', RATE.target, ...cap, ...gop, ...webm];
    default: // libvpx-vp9, 10-bit (profile 2), quality constrained by the cap
      return [...input, ...toYuv, '-c:v', 'libvpx-vp9', '-pix_fmt', 'yuv420p10le', '-profile:v', '2', '-crf', '24', '-b:v', RATE.max, ...cap,
        '-deadline', 'good', '-cpu-used', opt('cpu-used', '2'), '-row-mt', '1', '-tile-columns', '2', '-auto-alt-ref', '1', '-lag-in-frames', '25', ...gop, ...webm];
  }
}

if (videoOut) {
  videoOut = path.resolve(videoOut);
  if (transparent && !/\.mov$/i.test(videoOut)) { videoOut = videoOut.replace(/\.[^.\\/]+$/, '') + '.mov'; console.log('Fundo transparente → ProRes 4444 com alfa: ' + videoOut); }
  const probe = spawnSync(ffmpegBin, ['-hide_banner', '-encoders'], { encoding: 'utf8' });
  if (probe.error) fail(`não encontrei o ffmpeg ("${ffmpegBin}"). Instale-o e coloque no PATH, ou use --ffmpeg C:\\caminho\\ffmpeg.exe`);
  const want = '.' + (transparent ? 'mov' : format);
  if (!transparent && !videoOut.toLowerCase().endsWith(want)) { videoOut = videoOut.replace(/\.[^.\\/]+$/, '') + want; console.log('Arquivo de saída: ' + videoOut); }
  const need = encoderName();
  const gpuEnc = /nvenc|amf/.test(need);
  if (!new RegExp('(^|\\s)' + need + '(\\s|$)', 'm').test(probe.stdout)) fail(`este ffmpeg não tem o codificador ${need}.` + (gpuEnc ? ' Use um ffmpeg com NVENC e AMF (ex.: build "full" do gyan.dev) ou --codificador cpu.' : ''));
  if (gpuEnc && RW > 4096) console.warn('Aviso: os codificadores de GPU aceitam no máximo 4096 px de largura em HEVC na maioria das placas.');
}

// ----- browser --------------------------------------------------------------
const q = new URLSearchParams({ ui: '0', res });
if (has('sem-textos')) q.set('legendas', '0');
const capLang = opt('legendas', 'pt');
if (!['pt', 'en'].includes(capLang)) fail('--legendas deve ser pt ou en');
if (capLang === 'en' && !has('sem-textos')) q.set('legendas', 'en');
if (has('mitig')) q.set('mitig', '1');
const ar = opt('ar', 'tipico');
if (!['tipico', 'limpo'].includes(ar)) fail('--ar deve ser tipico ou limpo');
q.set('ar', ar);

const angle = opt('angle', renderMode === 'cpu' ? 'swiftshader' : process.platform === 'win32' ? 'd3d11' : process.platform === 'darwin' ? 'metal' : 'default');
const exe = opt('executavel');
const browser = await chromium.launch({
  // macOS: Playwright's headless Chromium (no window; the system Chrome lost the WebGL context in the middle of preparation).
  // One-time install: node node_modules/playwright-core/cli.js install --only-shell chromium
  ...(exe ? { executablePath: exe } : (process.platform === 'darwin' && !opt('navegador')) ? {} : { channel: opt('navegador', process.platform === 'win32' ? 'msedge' : 'chrome') }),
  headless: true,
  args: ['--ignore-gpu-blocklist', '--use-angle=' + angle, ...(renderMode === 'cpu' ? ['--enable-unsafe-swiftshader'] : ['--enable-gpu'])],
});
// The WebGL context may be lost mid-work (GPU restarted by the browser). The page is reopened
// and work resumes where it stopped; no frame from a lost context goes into the video.
let page = null;
const ctxLost = () => page.evaluate(() => { const c = document.getElementById('gl').getContext('webgl2'); return !c || c.isContextLost(); });
async function openPage() {
  if (page) await page.close().catch(() => {});
  page = await browser.newPage({ viewport: { width: 1280, height: 720 } });
  page.on('pageerror', (e) => console.error('Erro na página:', e.message));
  await page.goto(pathToFileURL(html).href + '?' + q.toString(), { timeout: 900000 });
  await page.waitForFunction(() => window.OXAPI && window.OXAPI.ready, null, { timeout: 900000 });
}
async function prepared() {
  for (let k = 1; k <= 5; k++) {
    let c = null, err = '';
    try { c = await page.evaluate(async () => { await OXAPI.prepare(); return OXAPI.counts; }); } catch (e) { err = e.message.split('\n')[0]; }
    if (c && !(await ctxLost())) return c;
    console.warn(`\nPreparo falhou (tentativa ${k} de 5)${err ? ': ' + err : ': contexto WebGL perdido'}. Abrindo a página de novo…`);
    await openPage();
  }
  fail('o contexto WebGL foi perdido em 5 tentativas seguidas de preparo.');
}
// The first time on a computer the browser compiles the Starmind shaders, which can take a few minutes.
console.log('Abrindo a página (na primeira vez, a compilação dos shaders pode levar alguns minutos)…');
await openPage();
const { duration, fps, gl } = await page.evaluate(() => {
  const c = document.getElementById('gl').getContext('webgl2');
  const d = c && c.getExtension('WEBGL_debug_renderer_info');
  return { duration: OXAPI.duration, fps: OXAPI.fps, gl: d ? c.getParameter(d.UNMASKED_RENDERER_WEBGL) : '?' };
});
const f0 = Math.round(parseFloat(opt('de', '0')) * fps);
const f1 = Math.min(Math.round(parseFloat(opt('ate', String(duration))) * fps), Math.round(duration * fps));
const vfps = fps / every;
console.log(`Duração ${duration}s · ${fps} fps · quadros ${f0}–${f1} · ${res}`);
console.log(`Renderização 3D: ${renderMode.toUpperCase()} (${gl})`);
if (renderMode === 'gpu' && /swiftshader|llvmpipe|software/i.test(gl)) console.warn('Aviso: o navegador caiu para renderização por software — a GPU não foi usada.');
const ENC_LABEL = { hevc_videotoolbox: 'H.265 10 bits — VideoToolbox (Apple)', hevc_nvenc: 'H.265 10 bits — NVENC (GPU NVIDIA)', hevc_amf: 'H.265 10 bits — AMF (GPU AMD)', libx265: 'H.265 10 bits — libx265 (CPU)',
  av1_nvenc: 'AV1 10 bits — NVENC (GPU NVIDIA)', av1_amf: 'AV1 10 bits — AMF (GPU AMD)', 'libvpx-vp9': 'VP9 10 bits — libvpx (CPU)', prores_ks: 'ProRes 4444 + alfa (CPU)' };
if (videoOut) console.log(`Vídeo: ${ENC_LABEL[encoderName()]}${transparent ? '' : ` · teto ${maxMbps} Mbps`} → ${videoOut}`);
if (writePng) console.log(`PNGs → ${pngDir}`);

// ----- ffmpeg (entrada por pipe) ------------------------------------------
let ff = null, ffDone = null;
if (videoOut) {
  ff = spawn(ffmpegBin, ffmpegArgs(vfps), { stdio: ['pipe', 'ignore', 'pipe'] });
  let errTxt = '';
  ff.stderr.on('data', (d) => { errTxt += d; if (errTxt.length > 20000) errTxt = errTxt.slice(-20000); });
  ffDone = new Promise((resolve) => ff.on('close', (code) => resolve({ code, errTxt })));
  ff.stdin.on('error', () => {});
}
const writeFF = (buf) => new Promise((resolve) => { if (ff.stdin.write(buf)) resolve(); else ff.stdin.once('drain', resolve); });

// preparation: exposure curve of the whole video and naked-eye counts (the captions use these numbers)
console.log('Preparando: medindo a exposição de cada cena e contando os satélites visíveis…');
const counts = await prepared();
for (const c of counts) if (c.naked !== undefined) console.log(`  ${c.cena}: ${c.naked} visíveis a olho nu, ${c.above} iluminados e ${c.inSky} acima do horizonte`);
if (videoOut) fs.writeFileSync(videoOut.replace(/\.[^.\\/]+$/, '') + '_contagens.json', JSON.stringify(counts, null, 1));

const t0 = Date.now(); let n = 0;
const total = Math.floor((f1 - f0) / every) + 1;
for (let f = f0; f <= f1; f += every) {
  const file = path.join(pngDir, `quadro_${String(f).padStart(5, '0')}.png`);
  if (!videoOut && !has('refazer') && fs.existsSync(file)) continue;
  let data = await page.evaluate((t) => OXAPI.captureFrame(t), f / fps);
  for (let k = 1; await ctxLost(); k++) {
    if (k > 5) fail(`o contexto WebGL foi perdido 5 vezes seguidas no quadro ${f}.`);
    console.warn(`\nContexto WebGL perdido no quadro ${f}. Abrindo a página de novo e refazendo o quadro…`);
    await openPage(); await prepared();
    data = await page.evaluate((t) => OXAPI.captureFrame(t), f / fps);
  }
  const buf = Buffer.from(data.slice(data.indexOf(',') + 1), 'base64');
  if (writePng) fs.writeFileSync(file, buf);
  if (ff) { if (ff.exitCode !== null) break; await writeFF(buf); }
  n++;
  const el = (Date.now() - t0) / 1000;
  process.stdout.write(`\rquadro ${f}/${f1} · ${(el / n).toFixed(2)} s/quadro · faltam ~${Math.ceil((el / n) * (total - n) / 60)} min   `);
}
await browser.close();
if (ff) {
  ff.stdin.end();
  const { code, errTxt } = await ffDone;
  if (code !== 0) {
    const nv = /libcuda|nvenc|No capable devices|OpenEncodeSessionEx|driver/i.test(errTxt) && encoder === 'gpu' && !transparent;
    const av1old = /av1/.test(encoderName()) && /not supported|No capable|Unsupported|codec not/i.test(errTxt);
    const amd = encoder === 'amd' && !transparent;
    fail(`o ffmpeg terminou com erro (${code}):\n${errTxt.trim().split('\n').slice(-6).join('\n')}` +
      (nv ? '\n\nO NVENC não abriu: confira se a placa é NVIDIA, se o driver está atualizado e se outro programa não está usando todas as sessões do codificador. Ou use --codificador cpu.' : '') +
      (av1old ? '\n\nEsta placa provavelmente não codifica AV1 (NVIDIA: RTX 40 ou mais nova; AMD: RX 7000 ou mais nova). Use --formato mp4 ou --codificador cpu.' : '') +
      (amd ? '\n\nO AMF não abriu: confira se a placa é AMD Radeon, se o driver Adrenalin está atualizado e se o ffmpeg é recente (6.1 ou mais novo). Ou use --codificador cpu.' : ''));
  }
  console.log(`\nVídeo pronto: ${videoOut}`);
} else console.log('\nPronto.');
