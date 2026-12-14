# Starmind

Portuguese version: [README.pt.md](README.pt.md).

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25068211.svg)](https://doi.org/10.5281/zenodo.25068211)
[![arXiv](https://img.shields.io/badge/arXiv-2612.18584-b31b1b.svg)](https://arxiv.org/abs/2612.18584)

Simulation, analysis scripts, results and manuscript of

> Pedro Pallotta, *One million satellites in the night sky: a physical simulation of the naked-eye visibility of the Starmind constellation* (2026), preprint [arXiv:2612.18584](https://arxiv.org/abs/2612.18584), not yet peer reviewed. Portuguese title: *Um milhão de satélites no céu noturno*.

Physical simulation, in WebGL, of SpaceX's Starmind constellation: the Earth seen from the **AI1** satellite and the sky seen from the ground, with the naked eye, from 2026 to 2040, following the FCC milestones (up to 1,000,000 satellites). Video output in 4K or Full HD at 60 fps, with captions in the style of the cards of Gerador de Lowers (a lower-third caption generator).

The work estimates how many satellites of the constellation would be visible to the naked eye from a dark tropical site, with no brightness mitigation. For each satellite the simulation computes position, the brightness of each surface, the Earth's shadow and the sky background, which sets the limiting magnitude in each direction.

![Sky in 2040, Chapada dos Veadeiros, naked eye](images/sky-2040.jpg)

<sub>2040, full constellation. Chapada dos Veadeiros (Goiás, Brazil), new-moon night in August, Sun 14° below the horizon, naked eye: 20,751 satellites visible in the reference scenario (from 16 thousand to 25 thousand, depending on the local time of the planes). Stars from the Yale catalogue and real terrain (SRTM).</sub>

## Gallery

### View from the AI1 satellite (600 km, Sun-synchronous orbit)

<table>
<tr>
<td><img src="images/orbit-ai1.jpg" alt="Patagonia at dusk seen from the AI1"></td>
<td><img src="images/orbit-andes.jpg" alt="Andes and Argentina seen from 600 km"></td>
</tr>
<tr>
<td><sub>Patagonian coast over the terminator, LTAN 18:00</sub></td>
<td><sub>Andes and the Argentine plains, LTAN 10:30</sub></td>
</tr>
<tr>
<td><img src="images/orbit-glint.jpg" alt="Specular reflection of the Sun on the South Atlantic"></td>
<td><img src="images/orbit-night.jpg" alt="City lights of south-eastern Brazil at night"></td>
</tr>
<tr>
<td><sub>Specular reflection of the Sun on the South Atlantic, wind of 7 m/s</sub></td>
<td><sub>Rio de Janeiro and São Paulo at night, airglow on the limb</sub></td>
</tr>
</table>

![Shells of the constellation above the limb, night side](images/orbit-constellation.jpg)

<sub>Night side from the AI1: the shells of the constellation above the limb.</sub>

<sub>The five images in this section and the two in "Sky and terrain" are from an earlier version of the simulation (randomly generated stars, single-scale-height atmosphere).</sub>

### Naked-eye sky, year by year

Same new-moon night of August or September, same position of the Sun (14° below the horizon, 55 min after sunset), same framing (towards east-north-east, 80° field of view).

<table>
<tr>
<td><img src="images/sky-2026.jpg" alt="2026"></td>
<td><img src="images/sky-2035.jpg" alt="2035"></td>
</tr>
<tr>
<td><sub><b>2026.</b> No Starmind satellite in orbit</sub></td>
<td><sub><b>2035.</b> 100,000 satellites (10% milestone). Visible: 1,773</sub></td>
</tr>
<tr>
<td><img src="images/sky-2038.jpg" alt="2038"></td>
<td><img src="images/sky-2040.jpg" alt="2040"></td>
</tr>
<tr>
<td><sub><b>2038.</b> 500,000 satellites (50% milestone). Visible: 6,970</sub></td>
<td><sub><b>2040.</b> 1,000,000 satellites. Visible: 20,751</sub></td>
</tr>
</table>

### 2040: twilight and midnight

<table>
<tr>
<td><img src="images/sky-2040.jpg" alt="2040, 56 min after sunset"></td>
<td><img src="images/sky-2040-midnight.jpg" alt="2040, midnight"></td>
</tr>
<tr>
<td><sub>56 min after sunset: 82,589 sunlit satellites above the horizon, 20,751 visible to the naked eye</sub></td>
<td><sub>Midnight of the same night: the 53,543 satellites above the horizon are in the Earth's shadow. Visible: 0</sub></td>
</tr>
</table>

At the Chapada, in August, the Sun is 88° below the horizon at midnight, and the Earth's shadow covers all the shells (up to 1,002 km) over the whole sky. The satellites appear in the first and the last hours of the night.

### 2040 with and without brightness mitigation

<table>
<tr>
<td><img src="images/sky-2040.jpg" alt="2040 without mitigation"></td>
<td><img src="images/sky-2040-mitigated.jpg" alt="2040 with Starlink-standard mitigation"></td>
</tr>
<tr>
<td><sub>No mitigation. Visible to the naked eye: 20,751</sub></td>
<td><sub>Brightness reduction at the Starlink standard (12 times). Visible to the naked eye: 7,968</sub></td>
</tr>
</table>

| Scene | Satellites in orbit | Sunlit above the horizon | Visible, typical air | Visible, clean air | With Starlink reduction, typical air | With Starlink reduction, clean air |
|---|---|---|---|---|---|---|
| 2026 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2027 | 2 | 0 | 0 | 0 | 0 | 0 |
| 2035 | 100,000 | 8,204 | 1,773 | 1,911 | 518 | 552 |
| 2038 | 500,000 | 25,036 | 6,970 | 7,390 | 2,613 | 2,787 |
| 2040 | 1,000,000 | 82,589 | 20,751 | 22,235 | 7,968 | 8,604 |
| 2040, meia-noite (2040, midnight) | 1,000,000 | 0 | 0 | 0 | 0 | 0 |

The numbers are for the middle instant of each scene and depend on the assumptions listed below, mainly on the reflectance of the solar array. "Sunlit" satellites are those that receive at least 1% of the sunlight. The images and the video use typical air, which is the default.

### Sky and terrain

<table>
<tr>
<td><img src="images/milky-way.jpg" alt="Milky Way over the whole sky"></td>
<td><img src="images/andes-alpenglow.jpg" alt="Alpenglow in the Andes"></td>
</tr>
<tr>
<td><sub>Whole sky (180°), Cerro Pachón, June: Galactic centre at the zenith, airglow at the horizon</sub></td>
<td><sub>Cerro Pachón at sunset: alpenglow on the snow-covered peaks of the cordillera</sub></td>
</tr>
</table>

## Shells authorised by the FCC

![Orbital shells of order DA 26-1273](images/fcc-shells-en.svg)

| Shell | Altitude (km) | Width (km) | Inclination | Sub-shells × planes | Maximum in the letter | Satellites in the model | Status | Plane relative to the Sun |
|---|---|---|---|---|---|---|---|---|
| 1 | 550–568 | 18 | 26–32° | 10 × 30 | 99,900 | 83,414 | authorised | nodes at all longitudes |
| 2 | 565–585 | 20 | 97.7° | 10 × 2 | 99,980 | 83,414 | authorised | Sun-synchronous: fixed local time |
| 3 | 686–718 | 32 | 30° | 25 × 30 | 249,750 | 206,411 | pending a disposal plan | nodes at all longitudes |
| 4 | 707–744 | 37 | 97.2° | 22 × 2 | 244,860 | 206,411 | pending a disposal plan | **not** Sun-synchronous: the local time falls behind by ~3.1 h per year |
| 5 | 946–978 | 32 | 30° | 25 × 30 | 249,750 | 210,175 | pending a disposal plan | nodes at all longitudes |
| 6 | 967–1,002 | 35 | 99.4° | 22 × 2 | 253,880 | 210,175 | pending a disposal plan | Sun-synchronous: fixed local time |

Source: FCC order DA 26-1273, 25 November 2026, and the SpaceX letter to the FCC of 29 May 2026, from which the order takes the table. Neither gives the local time of the planes (LTAN) or the tolerance on the node.

**Satellites per shell, and planes.** The maxima in the letter add up to 1,198,120 for an authorised total of 1,000,000; the simulation divides the total in proportion to the maxima, by altitude band (16.7% below 600 km, 41.3% between 686 and 744 km and 42.0% between 946 and 1,002 km), with half of each band at each inclination. In shells 2, 4 and 6, the letter gives two planes per sub-shell. The simulation default puts one plane with the ascending node at 06:00 and another at 18:00, with an offset specific to each plane, uniform within ±10° (±40 min). The selector "Planos polares" ("Polar planes") switches to the same planes with exact nodes, or to all satellites at 18:00 ± 45 min (one plane per satellite). In 2040 at dusk, the three cases give 20,751, 15,920 and 25,237 visible satellites. With exact nodes, no satellite of shells 2 and 6 is visible at dusk: in a plane over the terminator, the observer sees the rear side of the arrays. The scripts are `analysis/planes.py` and `analysis/uncertainty.py`.

**Shell 4.** The Sun-synchronous inclination between 707 and 744 km is 98.3°, not 97.2°. With 97.2°, the node precesses 313° per year instead of 360°, and the local time of the plane falls behind by about 3.1 h per year. The simulation launches these satellites into the 18:00 plane and lets the plane drift from the launch date of each one. In 2040 the planes of this shell are spread around 11:00. Shells 2 and 6 have the Sun-synchronous inclinations of their altitudes (97.7° and 99.4°) and keep their local time.

**Dusk and dawn are not the same.** Sun-synchronous planes keep their local time relative to the mean Sun, and the true Sun runs up to 16 minutes ahead or behind over the year (equation of time). With the Sun ahead (12 minutes in early October), the 18:00 planes lie further into the night at dusk and further into the day at dawn, and the dusk count is higher; with the Sun behind (6 minutes in early August), the dawn count is higher. For that reason, in the 2040 scene, dawn has about 4% more visible satellites than dusk. Shell 4, which has drifted away from 18:00, appears only at dusk.

## Files

| File | Content |
|---|---|
| `Starmind.html` | Simulation, video sequence and rendering API |
| `css/style.css`, `js/interface.js` | Panel and timeline, from the animation engine |
| `js/render/video.js`, `js/render/sar-h264.js` | Video recording from the interface (WebCodecs), from the animation engine |
| `js/vendor/` | mp4-muxer and webm-muxer, with their licences |
| `js/fonts.js` | Embedded Rajdhani and Inter (OFL, `js/LICENSE-fonts-OFL.txt`) |
| `js/data/stars.js` | 9,096 stars of the Yale Bright Star Catalogue |
| `textures/*.jpg`, `textures/textures.js` | Earth textures (day, night, clouds, water mask) and the version embedded in base64 |
| `textures/terrain.js` | Real terrain of the Chapada dos Veadeiros (NASA SRTM) |
| `tools/` | Scripts that generate `stars.js` and `terrain.js` from the original data |
| `textures/make-textures.py` | Generates `textures/textures.js` from the JPGs |
| `render/` | Batch rendering from the command line (Node, Playwright and ffmpeg) |
| `analysis/` | Scripts that redo the counts and tables of the paper, with the results of the last run (`analysis/results/`). [`analysis/README.md`](analysis/README.md) maps each script to the tables and sections it feeds |
| `paper/pt/` | Manuscript in Portuguese, the reference version: exports of the working document (Markdown and HTML), its figures, the script that typesets the PDF in the Brazilian ABNT format, and the PDF. See [`paper/README.md`](paper/README.md) |
| `paper/en/` | Manuscript in English (LaTeX, Open Journal of Astrophysics style, with the compiled PDF and the figure scripts). See [`paper/README.md`](paper/README.md) |
| `images/` | Images of this document |
| `CITATION.cff`, `.zenodo.json` | Citation and Zenodo metadata |

## Reproducing the numbers of the manuscript

Requirements: Windows with Microsoft Edge, a graphics card with WebGL2, and Python 3 with `websockets` and `numpy`.

```
cd analysis
python reference.py
```

Each script opens the simulation in headless Edge, asks for the counts and writes a JSON file to `analysis/results/`. Run one script at a time (they share one debugging port). The simulation is deterministic: the same file gives the same numbers. Model variants (another reflectance, another pointing, and so on) are made by replacing one anchored piece of text of `Starmind.html` in a temporary copy; the versioned file is never changed. Details in [`analysis/README.md`](analysis/README.md).

The English PDF is built from `paper/en/` with LaTeX (`pdflatex`, `bibtex`) or Tectonic; see [`paper/README.md`](paper/README.md).

## Opening

Double-click `Starmind.html`, in Chrome or Edge, on a machine with a graphics card that supports WebGL2. It works with no server and no internet connection.

The first time it is opened on a computer, the browser compiles the shaders and the page can take a few minutes to appear. On later openings, it takes a few seconds.

The interface is in Portuguese. Below, each label is quoted verbatim, with its English meaning in parentheses the first time it appears.

### Simulation

"Observador" ("Observer") chooses between the free simulation and the video sequence:

| Option | Content |
|---|---|
| Órbita do AI1 (AI1 orbit) | View from the satellite at 600 km: nadir, horizon ahead, astern, Sun side, night side, free, and nearest satellite (the camera follows it) |
| Solo (Ground) | Sky seen from a site, in perspective or whole sky (180°), with the count of satellites visible to the naked eye |
| Sequência do vídeo (Video sequence) | Script of the video with the captions, on the timeline |

"Brilho dos satélites" ("Satellite brightness": no reduction, or Starlink-standard reduction) and "Ar" ("Air": typical or clean) apply to the free simulation, to the video sequence and to the recording.

In the free simulation, dragging changes the camera direction, scrolling changes the field of view, and the space bar pauses time. `H` hides or shows the interface and `P` opens or closes the panel.

**Date and time** (free simulation):

- **Tempo** ("Time"): paused, real time, or accelerated (up to 1200×).
- **Data e hora** ("Date and time"): on the ground, in the local time of the chosen site, with the time zone and daylight saving time of each country; in orbit, in UTC. On opening, the computer's date and time are used.
  - Type `dd/mm/aaaa hh:mm` (day/month/year; or just `dd/mm/aaaa`, keeping the time) and press Enter. The date is applied only on Enter or on leaving the field; invalid text gets a red border and Esc undoes it.
  - ↑/↓ in the field: ±1 hour; Shift+↑/↓: ±1 day. The 📅 button opens the browser's calendar.
- **Após o pôr do sol** ("After sunset", ground): from 3 h before to 12 h after sunset of that night.
- **Buttons**: Agora (Now), Pôr do sol (Sunset), Sol a −18° (Sun at −18°, end of astronomical twilight) and Meia-noite (solar midnight).
- **Satélites** ("Satellites"): "Conforme a data" ("By date") uses the number already launched on the chosen date (FCC milestones: 100 thousand in July 2035, 500 thousand in July 2038, 1 million in July 2040, with launches spread between them).
- **Milestone line**: below the buttons, the milestones of the constellation (2 AI1 prototypes in July 2027; 100 thousand, 500 thousand and 1 million in July 2035, 2038 and 2040) with a cursor at the current date. Clicking a milestone goes to dusk on that day (Sun at −14°) and sets the quantity to "Conforme a data". Below the line: how many satellites are in orbit on that date, and the next milestone.
- **Ir para** ("Go to"): the milestones and the nights of the video scenes (new moon of August or September, Sun at −14°, and midnight of 2040). The nights of the video use the same quantity as the scene: the exact number of the milestone.
- The HUD shows "Em órbita na data" ("In orbit on this date") and "Próximo marco" ("Next milestone").

**Bússola** ("Compass"; ground, free simulation): the cardinal and intercardinal points (N, NE, L, SE, S, SO, O, NO, Portuguese abbreviations: L = east, O = west) appear above the horizon of the view, and a compass rose in the lower-left corner shows where one is looking, in degrees and with the elevation. In the whole-sky view (180°) the image is the sky seen from below, with east on the left, and the rose follows the same orientation. The "Bússola" option in the panel turns both off (the choice is stored in the browser; also `?bussola=0`). The compass appears only on screen: it is not included in the video or in the PNG.

**Resolução de exibição** ("Display resolution"; free simulation):

| Option | Computed image |
|---|---|
| 50% and 75% of the window | fraction of the window size, enlarged on screen (faster) |
| 100% of the window (default) | the window size, in real screen pixels |
| 4K | at least 3840 × 2160, reduced to fit the window |
| Máxima (Maximum) | 4K with the same calculation as the recording: 2 sub-frames of the scene and 4 of the satellites (motion blur) |

The choice is stored in the browser. Below the option, the panel shows the graphics card the browser is using, and the HUD shows the resolution and the frames per second. If "desenho por software (CPU)" ("software rendering (CPU)") appears, the browser's hardware acceleration is turned off.

### Video sequence

On entering the sequence, the page measures the exposure of each scene and counts the visible satellites (a few seconds). After that, each frame is a function only of the video time: the same instant always produces the same image.

- **Timeline**, at the bottom: play, pause, previous and next scene, exact frame and speed. Shortcuts: space, ←/→ (one frame), Shift+←/→ (1 s), Home.
- **Formato de saída** ("Output format"): 4K (default) or Full HD, always at 60 fps.
- **Pré-visualização** ("Preview"): 25%, 50% or 100% of the output format, or "Máxima" ("Maximum"): 100% with the sub-frames of the recording, identical to the recorded frame. The recording is always made at the full format.
- **Legendas** ("Captions") and **Repetir** ("Loop").
- **Duração das cenas** ("Scene durations"): editable, with a minimum of 6 s per scene. A duration of 0 removes the scene from the sequence (it is struck through in the panel and comes back with any duration greater than zero); at least one scene must remain. The opening caption with the site goes to the first ground scene of the sequence, and the credits to the last seconds of the last scene.

### URL parameters

The parameter names and some of their values are Portuguese words; they are given here as they must be typed.

| Parameter | Values |
|---|---|
| `t` | UTC instant of the free simulation, e.g. `t=2040-08-07T21:58:00Z` |
| `exib` | display resolution of the free simulation: `0.5`, `0.75`, `1`, `4k` or `max` |
| `bussola` | `bussola=0`: no compass; `bussola=1`: with compass |
| `mode` | `orbit`, `ground`, `video` |
| `loc` | latitude, longitude, altitude (km), terrain style (0 smooth, 1 mountain range, 2 procedural plateau, 3 real terrain of the Chapada) and, optionally, the time zone (e.g. `America/Sao_Paulo`; without it, local time follows the meridian), e.g. `loc=-14.13,-47.51,1.1738,3`. The altitude is that of the eye; the terrain is 1.80 m below it |
| `proj` | `persp` or `sky` |
| `gaz`, `gel`, `fov` | azimuth, elevation and field of view, in degrees (field from 0.1° to 120°) |
| `view` | orbit view: `nadir`, `fwd`, `aft`, `sun`, `anti`, `free` or `near` (follows the nearest satellite) |
| `forma` | `forma=0`: nearby satellites only as points, without the 3D shape |
| `layers` | `0` no shell, `600` authorised shells, `2000` all |
| `qty` | `0.1`, `0.5`, `1` (fraction of 1,000,000, in launch order) or `data` (those already launched on the date) |
| `ssoltan` | planes of shells 2, 4 and 6: `p10` two planes per sub-shell (06:00 and 18:00) with nodes within ±10° (default), `ex` the same planes with exact nodes, `dd` all at 18:00 ± 45 min, `all` spread from 0 to 24 h |
| `mitig` | `mitig=1`: brightness reduction at the Starlink standard |
| `ar` | `tipico` (typical, default) or `limpo` (clean): amount of aerosol in the air |
| `speed` | `0` paused, `1` real time, up to `1200` |
| `ev` | exposure compensation, in EV |
| `res` | video format: `4k` (default) or `fullhd`. Any other value becomes 4K |
| `vt`, `autoplay` | with `mode=video`: initial instant of the video, in seconds, and `autoplay=1` |
| `legendas` | `legendas=0`: video without captions |
| `ui` | `ui=0`: no panel (`H` shows it again) |
| `clean` | no interface and no cursor (image capture) |

## Video recording

The video is produced only in **4K (3840 × 2160)** or **Full HD (1920 × 1080)**, always at **60 fps**.

### From the interface

In the panel, under "Exportar vídeo · 60 fps" ("Export video · 60 fps"):

1. **Formato** ("Format"): MP4 (H.265 10-bit → H.265 8-bit → H.264) or WebM (AV1 → VP9, smaller files).
2. **Codificador** ("Encoder"): graphics card (GPU) or processor (CPU). The recording follows exactly the format, the 60 fps and the encoder chosen, or stops with a message: nothing is switched automatically. On Windows, Chrome and Edge offer the GPU only up to Full HD at 60 fps; at 4K and 60 fps the GPU is refused, and the options are the "CPU" encoder or the batch renderer, which uses the GPU (NVENC, H.265 10-bit) through ffmpeg.
3. **Qualidade** ("Quality"): YouTube (40 Mbps in 4K, 12 Mbps in Full HD), Alta (High, 1.5×) or Leve (Light, 0.6×).
4. **Gravar só um trecho** ("Record only a segment"), optional, in seconds.
5. **Gravar vídeo…** ("Record video…"): choose where to save. The bar shows the progress, and **Cancelar** ("Cancel") stops it.

**Salvar PNG deste quadro** ("Save PNG of this frame") saves the current frame of the sequence, in the output format.

The recording uses the output format, the satellite brightness and the air chosen in the panel. File format, encoder and quality are stored in the browser. The output format always opens at 4K.

### In batch, from the command line (advanced option)

For H.265 10-bit guaranteed by ffmpeg (NVENC, AMF, VideoToolbox or libx265). Requirements: Node.js 18+, Edge or Chrome, and ffmpeg on the PATH. On macOS, WebGL uses Metal and the default encoder is Apple's (`--codificador apple`, `hevc_videotoolbox`); reference on an Apple M5 Pro: 0.21 to 0.26 s per frame in 4K.

The simple way is the menu `render/Render video.bat`. From the command line:

```
cd Starmind/render
npm install
node render.mjs --video ..\starmind_4k.mp4 --codificador gpu
node render.mjs --res fullhd --video ..\starmind_fullhd.mp4 --codificador cpu
node render.mjs --mitig --video ..\starmind_mitigado_4k.mp4 --codificador amd
node render.mjs --video ../starmind_4k.mp4 --codificador apple        (macOS)
node render.mjs --res 4k-vertical --sem-textos --paralelo 4 --video ../starmind_vertical_4k.mp4
```

- **Vertical (9:16):** `--res 4k-vertical` (2160×3840) or `fullhd-vertical` (1080×1920), always 60 fps. Ground scenes have their own framing: horizon and terrain in the bottom ~20% and the sky up to ~55°, pointing at 105° (opposite the set Sun), with the dome clear of the Earth's shadow and the filled sky in the same frame; the whole-sky scene becomes a view from the horizon to beyond the zenith (116°).
- **Parallel:** `--paralelo N` opens N browsers, each with a segment of the video, and joins the segments without re-encoding. Each frame depends only on time, so the result is identical to that of a single browser. On an Apple M5 Pro, with 4 browsers: ~10 frames/s in 4K (162 s of video in 16 min), against ~6 with one.
- **macOS:** the script uses Playwright's headless Chromium (no window). The installed Chrome lost the WebGL context in the middle of the preparation. One-time installation: `node node_modules/playwright-core/cli.js install --only-shell chromium`. If the WebGL context drops anyway, the script reloads the page and redoes the frame; no frame from a lost context goes into the video.

Options: `--res 4k|fullhd`, `--formato mp4|webm`, `--codificador gpu|amd|apple|cpu`, `--qualidade youtube|alta|leve`, `--de s` and `--ate s` (segment, from/to), `--sem-textos` (no captions), `--mitig`, `--ar tipico|limpo`, `--render cpu` (no graphics card). The panel builds the command under "Renderização em lote" ("Batch rendering").

The script also writes `<vídeo>_contagens.json` (`<video>_counts.json`) with the counts of each scene.

## Video script

Scene names are the literal names shown in the panel.

| Scene | Duration | Content | Note in the caption |
|---|---|---|---|
| Órbita 2040, vizinhos (Orbit 2040, neighbours) | 14 s | From the AI1 (600 km), neighbouring sunlit satellites above the night side | real time; glint of the Sun on the arrays at the centre |
| Órbita 2040, teleobjetiva (Orbit 2040, telephoto) | 12 s | Neighbouring satellite at 52 km, at true scale (75 m span), followed by the camera | field of 0.21°, magnification 340× |
| Órbita 2040, acelerada (Orbit 2040, accelerated) | 10 s | Pass over the terminator with the full constellation | time accelerated 60× |
| 2026 | 10 s | Chapada dos Veadeiros (Goiás), new-moon night, Sun 14° below the horizon, no satellites | real time, naked eye |
| 2027 | 8 s | Two AI1 prototypes | real time, naked eye |
| 2035 | 10 s | 100,000 satellites (FCC 10% milestone) | real time, naked eye |
| 2038 | 10 s | 500,000 satellites (FCC 50% milestone) | real time, naked eye |
| 2040 | 14 s | 1,000,000 satellites (full constellation) | real time, naked eye |
| 2040, céu inteiro (2040, whole sky) | 12 s | The same instant in 180° projection | real time, naked eye |
| 2040, noite acelerada (2040, accelerated night) | 14 s | From the Sun at 8° to the Sun at 32° below the horizon: the satellites enter the Earth's shadow | time accelerated (computed factor, ~434×) |
| 2040, a faixa (2040, the band) | 12 s | Sun 26° below the horizon, looking south: the 30° shells are already in the Earth's shadow; what remains sunlit is the band of the Sun-synchronous orbits, from north to south, with empty sky on both sides | real time, naked eye |
| 2040, meia-noite (2040, midnight) | 10 s | The same night and the same framing, with the Sun 88° below the horizon | real time, naked eye |
| 2026, amanhecer (2026, dawn) | 8 s | Sun 14° below the horizon before sunrise, glow in the east, no satellites | real time, naked eye |
| 2040, amanhecer (2040, dawn) | 14 s | The camera pans from the east (glow) to the west | real time, naked eye |
| 2040, a noite inteira (2040, the whole night) | 16 s | From the end of twilight to the beginning of the next (Sun at −6°), looking south: the satellites vanish into the Earth's shadow, the small hours are empty and they come back before the Sun | time accelerated (computed factor, ~2,500×) |
| 2040, o anel (2040, the ring) | 16 s | The Earth seen from ~40,000 km, side-on relative to the Sun: the 6 shells as veils around the globe, the Sun-synchronous ones as arcs over the poles | Earth dimmed 2^20 (~1,000,000) times; satellites and stars at true brightness |

Total: 190 s. The earlier introduction (AI1 alone, 2026) remains in the panel with duration 0. Each ground scene uses the new-moon night of August or September of the respective year, with the Sun at the same position. Every scene that does not correspond to the eye in real time states the magnification, acceleration or dimming factor in its caption.

**The ring and the dimming of the Earth.** At 40,000 km, each satellite (75 m) has magnitude ~9; the sunlit Earth has a surface brightness ~20 EV above the ring. In a single real exposure, either the Earth shows and the satellites vanish, or the satellites show and the Earth is completely white. The scene dims only the Earth and the atmosphere, by 2^20 (parameter `ringdim`), like a coronagraph; the satellites, the stars and the Milky Way keep their true brightness, and the exposure is measured on the dimmed Earth. Lens flare from the Sun (at 65° from the axis) is turned off in this scene, as with a lens hood.

**Glint of the Sun on the arrays.** With the cell side pointed at the Sun, the glass returns the light towards the Sun: near the antisolar point the satellites become brighter. The adopted spread of the glint is ~1.4° (`SPEC_M = 0.025`). The lower limit comes from measurement: in the laboratory-measured reflection curve of the Starlink solar array, at 1° resolution, the specular peak is not resolved (Fankhauser, Tyson and Askari, 2023), and the solar disc is 0.53° across. The ~1.4° leave a margin for the flatness of the wing. The thermal deformation and the pointing error of a 32.5 m wing are not published. As a sensitivity case, with ~4° (`SPEC_M = 0.07`) the glint becomes wider and fainter (up to ~3 mag at the centre, falling off out to ~16°), and the 2040 naked-eye count changes by less than 0.1% (20,744 instead of 20,751). In the two orbit scenes with the constellation (neighbours and accelerated), the camera looks away from the Sun, and the glint appears as a bright cluster at the centre of the frame, about 6° in radius; in the accelerated night, it is a small patch in the east, visible only at the beginning of the scene. All three state this in their captions. The cluster appears concentrated because all satellites in the model have exactly the same orientation; pointing errors differing from one satellite to another would spread it. Turning the camera does not help: away from the antisolar side the arrays are edge-on, the satellites lose brightness and the sunlit Earth enters the frame.

## Physical model

- **Orbits.**
  - Circular orbits with J2 nodal precession, propagated on the GPU for 1,000,000 satellites.
  - Fixed, deterministic constellation: each satellite has an altitude, inclination, launch date and plane set by the seed, and the elements are carried forward to the date of each scene.
  - Ephemerides of the Sun and the Moon. Earth rotation by GMST.
- **Atmosphere.**
  - Rayleigh scattering, aerosol (Mie) and ozone absorption.
  - Aerosol at two levels, measured above the observer: clean air (optical depth of 0.04 at 550 nm) and typical air (0.12). The total extinction at the zenith of the Chapada is 0.17 and 0.25 magnitude per air mass.
  - Air density from the standard atmosphere (USSA 1976), tabulated up to 100 km.
  - Multiple scattering (Hillaire, 2020), with 576 directions per point.
  - Terminator with the exact area of the solar disc above the horizon. Illumination by the Sun and by the Moon, with its real phase.
- **Night sky.**
  - Airglow at 557.7 nm and 630 nm, with the extinction of the atmosphere below the layer.
  - Zodiacal light and diffuse starlight (Benn & Ellison, 1998).
  - Milky Way in Galactic coordinates.
  - Stars of the Yale Bright Star Catalogue (9,096 stars down to V ≈ 6.5 to 8), coloured by the B−V index and precessed from J2000 to the date.
  - Light pollution computed from NASA's night-time map (Black Marble) within a radius of 400 km.
  - Light of the satellites themselves scattered by the atmosphere, added to the sky background. Details in "Satellite light in the sky background".
- **Surface seen from orbit.**
  - Day and night textures, specular reflection from the ocean (Cox and Munk), clouds with shadows, city lights.
- **Surface seen from the ground.**
  - Chapada dos Veadeiros: real terrain from NASA's SRTM (30 m), in two maps, ±12 km and ±96 km around the observer.
  - Other sites: procedural terrain.
  - Self-shadowing, seasonal snow and aerial perspective.
- **Satellites.**
  - Earth's shadow as a cone, with the Sun as a disc (exact area of each strip of the disc, and limb darkening) and with the atmosphere in the light path: refraction, extinction and reddening. Details in "The Earth's shadow".
  - Atmospheric extinction between the satellite and the observer, from the same transmittance table as the sky.
  - Solar array of 840 m² (210 kW at 250 W/m², SpaceX figures) pointed at the Sun: diffuse reflection from the cell side and specular reflection from the glass.
  - Satellite bus as a diffuse sphere.
  - Radiator of 160 m², edge-on to the Sun and to the Earth: no direct Sun, lit only by earthshine.
  - In the orbit view, nearby satellites appear with the shape of the AI1. Details in "The shape of nearby satellites".
  - Earthshine: the sunlit Earth, with albedo 0.30, integrated over the cap that the satellite sees. It illuminates the bus, the cell side and the rear side of the array, and appears reflected in the glass.
  - Occultation by the terrain.
- **Naked eye.** Everything on the ground is seen as by the eye of a person 1.80 m tall. Details in "The eye's perspective".
  - Exposure limited to that of the dark-adapted eye. Loss of colour at low luminance.
  - Count made on the GPU by the same shader that draws the satellites: same shadow, same extinction, same earthshine, same terrain.
  - Limiting magnitude computed for each satellite, with the sky brightness in its direction (all-sky probe, without stars or satellites).

### The eye's perspective

On the ground, the image represents what a person 1.80 m tall sees with the naked eye.

- **Eye height**: 1.80 m above the ground. At the Chapada, the ground is at 1,172 m (SRTM) and the eye at 1,173.8 m.
- **Stars and satellites with a fixed angular size** (standard deviation of 4.3′; on the ground only, see "The shape of nearby satellites" for the orbit view). With zoom, the points grow on screen, as in an enlarged photograph, and the sky brightness does not change. In the 80° framing of the video scenes, a point is 0.8 pixel on a 1080p screen. The minimum is 0.7 pixel; below that, the point becomes larger than 4.3′. This happens only with very wide fields on small screens.
- **Adaptation to the whole sky**: the automatic exposure measures the mean of the sky above the whole horizon, weighted by the solid angle of each direction. It does not depend on the direction of view or on the zoom. The Moon enters through the light that reaches the eye (phase and extinction), independently of the size of its disc in the probe.
- **Eye limit**: the exposure never goes past the point at which a magnitude-6 star is at the threshold of visibility. This limit is fixed, so at night the zoom does not change the exposure.
- **Whole sky (180°)**: this is a sky map, not the view of the eye. The points are 0.8 pixel on a map 1080 pixels high, and the eye limit follows that size.

With zoom, the image does not show stars fainter than the eye would see: it magnifies what the eye sees, without acting as binoculars.

### The shape of nearby satellites

In the orbit view, a neighbour can pass within a few tens of kilometres of the AI1. The nearest ones are those of the shells from 550 to 585 km, 15 to 50 km below it. Over one orbit, on 26 November 2040, the nearest one is between 17 and 53 km away (median 37 km). 78% of the time it is a satellite of the Sun-synchronous shell from 565 to 585 km in a plane next to that of the AI1, moving at less than 100 m/s relative to it; the rest of the time, it is a satellite from another plane, crossing at up to 15 km/s. At 52 km, the 75 m span subtends 4.9′, and with zoom the shape of the satellite becomes visible. The telephoto scene follows the nearest of those that stay at the same distance until the end of the scene (variation below 5%).

- **Shape**: the figures on the official AI1 page (https://www.spacex.com/spacexsi/starmind): 75 m span, 30 m height, 210 kW array at 250 W/m² and 160 m² radiator. The layout of the parts follows the official images, and the width of each part follows from the areas:
  - array of 840 m² (210 kW ÷ 250 W/m²) in two wings of 32.5 × 12.9 m, with the cell side facing the Sun;
  - cubic bus of 4.5 m, with the same mean cross-section as the 30 m² sphere of the point calculation (the dimensions of the bus are not published);
  - radiator of 160 m² in two plates of 12.75 × 6.3 m, above and below the bus, perpendicular to the wings, edge-on to the Sun and to the Earth;
  - struts connecting the bus to the wings.
- **Light**: each surface receives the same light as in the point calculation, per unit area: direct Sun with the Earth's shadow, glint from the glass, earthshine, and the Earth reflected in the glass. With the array facing the camera, the sum over the image of the shape is within 5% of the brightness of the point. With the array nearly edge-on, the bus starts to dominate, and the shape (cubic bus) can have half the brightness of the point (spherical bus).
- **From point to shape**: the satellite changes from point to shape when the span covers 3 to 6 times the standard deviation of the point (at least 4 to 8 pixels). Within the transition range one fades out and the other fades in. The shape is drawn with depth and 4 samples per pixel, goes through the same blur as the points, and covers what is behind it.
- **Zoom as a lens**: in orbit, the point occupies the same fraction of the image at any field of view: in the default field of 70°, the same 4.3′ as before (0.93 pixel at 1080p). With zoom, the points do not grow and details appear, as with a telephoto lens. The image is the same in 4K and in Full HD. On the ground the eye rule still applies, with a fixed size of 4.3′.
- **"Satélite mais próximo" ("Nearest satellite") view**: points the camera at the nearest satellite and follows it while it is within 150 km. When a satellite is chosen, the zoom frames the span in about 40% of the image height. The mouse wheel still changes the zoom, down to 0.1°. The HUD shows the distance and the relative velocity.
- The shape has no shadows cast by one part on another and no cell texture. Off-pointed arrays and flares are not simulated.
- `?forma=0` turns off the shape and leaves only the points.

### What earthshine and specular reflection change

- **Earthshine.** For an observer on the ground at dusk, the visible satellites fly near the terminator, where they see little sunlit Earth. The flux that reaches them is 1% to 5% of the direct solar flux, and the effect on the naked-eye count is small. It matters more in the orbit view, over the day side (25% of the solar flux at the subsolar point).
- **Specular reflection.** With the array pointed at the Sun, the glass returns sunlight towards the Sun itself. The glint is seen only at phase angles of a few degrees, that is, on satellites within a few degrees of the antisolar point. From the ground, almost all of that region is in the Earth's shadow: the glint reaches only the satellites next to the edge of the shadow, early in the night. It appears more in the orbit view. The simulation does not include flares caused by off-pointed arrays.

### Satellite light in the sky background

With 1 million satellites, their summed light becomes significant in the sky brightness. In the 2040 scene, between 20° and 60° elevation, the light of all the satellites (1,100 to 1,250 S10 units) is greater than that of the sky background (990 to 1,200).

The atmosphere scatters part of that light, which becomes a diffuse glow and enters the sky background used to compute the eye limit. A sky map with the light of the satellites (32 × 32 cells) is the source. For each direction, the calculation adds single scattering (phase functions of air and aerosol, integrated vertically with the profiles of air, aerosol and ozone) and multiple scattering with the light reflected by the ground, from the same table that the sky model uses for moonlight. With the full Moon in place of the satellites, the result is at a median ratio of 1.00 to the full sky model (0.84 to 1.10). With the Moon lower, between 12° and 20° elevation, the ratio ranges from 0.80 to 1.14: the source is placed at the centre of a 5.6° cell, and near the horizon the extinction changes rapidly with elevation. Until November 2026 the calculation had only single scattering and gave about 40% of this value away from the source.

| Direction, 2040 scene | Natural sky, typical air | With satellite light | Natural sky, clean air | With satellite light |
|---|---|---|---|---|
| Zenith | 560 | 738 (+0.30 mag) | 597 | 705 (+0.18 mag) |
| 30° elevation, east | 693 | 1,248 (+0.64 mag) | 794 | 1,094 (+0.35 mag) |
| 15° elevation, east | 688 | 1,263 (+0.66 mag) | 896 | 1,278 (+0.39 mag) |

Values in S10 (220 S10 correspond to 21.9 mag/arcsec²). With brightness reduction at the Starlink standard, the increase falls to 0.02 to 0.07 magnitude.

- The satellites too faint for the eye, summed, brighten the background by at most 0.05 magnitude. The bright ones are what matter.
- Within 3° of each satellite, the halo stays with the point itself and does not enter the background.
- The effect on the dark adaptation of the eye is not in the model.

### The Earth's shadow

The shadow is neither a cylinder nor a sharp-edged cone. For each point of the solar disc, the ray that reaches the satellite crosses the atmosphere at some height, and the atmosphere does three things to it:

1. **Bends** the ray towards the Earth (refraction). The total bending is 1.03° for a ray grazing the ground, 0.42° at 10 km height and 0.09° at 20 km.
2. **Weakens and reddens** it (Rayleigh, aerosol and ozone, the same as for the sky). At 20 km height, 54% of the red, 18% of the green and 33% of the blue get through.
3. **Spreads** the light by differential refraction: neighbouring rays are bent by different angles, and the brightness falls to about 10% for rays grazing the ground.

The fraction of light that arrives is the integral of these effects over the solar disc. For a satellite at about 1,000 km:

| Centre of the Sun relative to the Earth's geometric limb | Red | Green | Blue | Cone without atmosphere |
|---|---|---|---|---|
| 0.9° below (57 km inside the geometric shadow) | 0.5% | 0.02% | 0% | 0% |
| 0.5° below | 3.7% | 0.4% | 0.02% | 0% |
| at the limb | 14% | 3.9% | 3.9% | 50% |
| 0.27° above (end of the geometric penumbra) | 36% | 17% | 29% | 100% |
| 0.6° above | 85% | 76% | 83% | 100% |
| 1.0° above | 99.7% | 99.6% | 99.3% | 100% |

- **Without atmosphere**, the penumbra of the cone is 34 km wide at 1,000 km altitude (±17 km around the cylinder).
- **With atmosphere**, the transition is about 120 km wide. In green light, half of the light arrives only with the Sun 0.47° above the limb: the effective shadow is some 30 km larger than the geometric one, because the lower atmosphere is almost opaque along a grazing path.
- **Refraction** lets faint red light through up to 1° inside the geometric shadow. It is the same light that reddens the Moon during eclipses.
- **In the count**, the effect is small: in the 2040 scene, about 2,000 of the 93 thousand satellites above the horizon are in the transition zone. At midnight in August, the satellite closest to the light is 28° inside the shadow.

Refraction enters only the light that illuminates the satellites. The positions of the stars and of the Sun in the sky are not refracted.

## Validation of the sky brightness

The sky brightness sets the limiting magnitude of the eye, so it was compared with measurements. Values in V, in mag/arcsec², at the zenith, with no Moon.

| Sun | Simulated, typical air | Simulated, clean air | Measured at Paranal (2,635 m) | Other measurements |
|---|---|---|---|---|
| −6° | 13.32 | 13.41 | 13.30 | 13.06 to 14.15 |
| −9° | 17.06 | 17.15 | 17.00 | 17.06 to 17.82 |
| −10° | 18.23 | 18.28 | 18.01 | |
| −12° | 19.94 | 19.91 | 19.67 | 19.81 to 20.30 |
| −13° | 20.37 | 20.32 | 20.34 | |
| −14° | 20.91 | 20.84 | 20.89 | |
| −15° | 21.07 | 20.99 | 21.32 | 21.00 to 21.75 |
| −16° | 21.19 | 21.11 | 21.41 | |
| −18° | 21.23 | 21.15 | 21.51 | |
| Midnight | 21.30 | 21.22 | 21.5 to 21.9 | 21.3 to 22.1 (annual means) |

Simulated at the Chapada (eye at 1,174 m: terrain at 1,172 m and 1.80 m height), natural sky, no satellites. Each value is the mean of 3 × 3 pixels of the all-sky probe (1.4°).

- **Paranal**: Patat, Ugolnikov & Postylyakov (2006). Down to −15°, the polynomial of their Table 1 (scatter of 0.18 mag). At −16° and −18°, the median of the points of their Fig. 5. Night: Patat (2003, 2008).
- **Other measurements**: Koomen et al. (1952), in Maryland (30 m) and at Sacramento Peak (2,800 m), converted from luminance; annual means at Mauna Kea and Cerro Tololo (Krisciunas 1997, 2007).
- **Difference at full night**: the zenith of the Chapada in August has the Milky Way and the ecliptic high in the sky, and the simulation includes the light pollution of the site (23.3 mag/arcsec² at the zenith). The full-night measurements are of fields away from the Milky Way.
- The agreement was obtained with no fitting factor. Before this revision, the simulation was about 1 magnitude too dark between −10° and −14° (multiple-scattering table with too few directions) and 0.3 to 0.6 magnitude too dark at full night (no zodiacal light or diffuse starlight).

To repeat the measurement: open the page and run `STARMIND.validarCeu()` ("validate sky") in the browser console.

## Assumptions

| Item | Adopted value | Reason |
|---|---|---|
| Satellites per shell | in proportion to the maxima in the SpaceX letter, by altitude band | the letter gives maxima that add up to 1,198,120 for a total of 1,000,000 |
| Launch order | shells below 600 km, then 686–744 km, then 946–1,002 km | the shells above 600 km depend on a disposal plan |
| Launch rate | constant between milestones: 2 in 2027, 100,000 in 2035, 500,000 in 2038, 1,000,000 in 2040 (on 1 July of each year) | the order fixes only the milestones |
| Quantity in the video scenes | the exact number of the milestone (2, 100,000, 500,000, 1,000,000), although the nights of the scenes fall one or two months after 1 July | the caption refers to the milestone; at the launch rate there would be, for example, 122,962 on 1 September 2035 |
| Altitude within the shell | uniform distribution over the range | actual distribution not published |
| Local time at launch (shells 2, 4 and 6) | two planes per sub-shell, at 06:00 and 18:00, with nodes within ±10° | the letter gives two planes per sub-shell, without the local time; the SpaceX filing cites nearly constant solar illumination |
| Inclination of shells 2 and 6 | exact Sun-synchronous value for the altitude of each satellite (within 0.05° of the nominal value) | this is what keeps the local time, as an operator of the orbit would do |
| Position along the orbit | drawn at random, without organised planes | number of planes not published |
| Diffuse reflectance of the solar array | 0.05 | AI1 reflectance not published; HJT cell with anti-reflection glass |
| Specular reflection from the glass | Fresnel with F0 = 0.02; spread of ~1.4° | glass with an anti-reflection coating. Measured lower limit: specular peak not resolved at 1° in the BRDF of the Starlink array (Fankhauser et al., 2023) and solar disc of 0.53°; the margin above that, for the flatness of the wing, is estimated |
| Rear side of the array | diffuse, 0.2 | material not published |
| Satellite bus | 30 m², albedo 0.3 (in the 3D shape, a 4.5 m cube) | thermal blankets and structure |
| Solar array | 840 m² | 210 kW ÷ 250 W/m², figures from the official page; the area is not published |
| Radiator | 160 m², two-sided, diffuse white paint (reflectance 0.8), edge-on to the Sun and to the Earth; earthshine on a vertical plate through the sphere view factor | area published; orientation from the official images; coating not published. Adds about 0.3% to the naked-eye count |
| Shape of the AI1 | wings of 32.5 × 12.9 m, bus of 4.5 m, radiator in two plates of 12.75 × 6.3 m above and below the bus; 75 m span, 30 m height | span, height and areas published; width of the parts deduced from the areas |
| Earth albedo (earthshine) | 0.30, uniform diffuse surface | mean albedo of the planet |
| Pointing of the solar array | cell side facing exactly the Sun at all times, in all shells | natural in the 18:00 Sun-synchronous shells, where the Sun is nearly perpendicular to the orbit; in the 30° shells and in shell 4 it requires the array to rotate once per orbit |
| Aerosol | optical depth of 0.12 (typical air) or 0.04 (clean air) at 550 nm above the observer; scale height of 1.5 km; spectral dependence λ^−1.3; single-scattering albedo 0.91 | usual values for clean continental air and for a very transparent night; no smoke from fires |
| Refraction in the Earth's shadow | refractivity of air at sea level of 2.76 to 2.81 × 10⁻⁴ (680 to 440 nm), proportional to density | Edlén formula and standard atmosphere |
| Solar limb darkening | linear, coefficient 0.6 | typical value in the visible |
| Starlink-standard brightness reduction | 12 times | measurement of Starlink V2 Mini (Mallama et al., 2023) |
| Airglow | 180 S10 at the zenith; layers at 557.7 nm at 95 km (4 km thick) and at 630 nm at 250 km (25 km) | between solar minimum (145) and maximum (275), Benn & Ellison (1998) |
| Eye height | 1.80 m above the ground | reference height of a standing adult |
| Size of the points (stars and satellites) | on the ground, standard deviation of 4.3′, fixed on the sky; in orbit, the same fraction of the image at any field (4.3′ at 70°; zoom as a lens) | reference of 0.8 pixel on a 1080p screen with an 80° field; the eye resolves about 1′, but smaller points would fall below one pixel |
| Adaptation of the eye | mean of the whole sky above the horizon, weighted by solid angle | the eye adapts to the field of view, not to what is at its centre |

## Code excerpts

J2 nodal precession (vertex shader):

```glsl
float n = sqrt(MU / (a * a * a));
float rdot = -1.5 * J2 * (REQ / aJ) * (REQ / aJ) * sqrt(MU / (aJ * aJ * aJ)) * cos(inc);
float u = aOrb.w + n * uT;          // argumento de latitude
float O = aOrb.z + rdot * uT;       // RAAN
```

Brightness of a satellite (direct Sun and earthshine), in the same shader used for the image and for the count:

```glsl
float nv = dot(uSun, v);                                    // cosseno do ângulo de fase
float Idif = RHO_ARR * A_ARR * max(nv, 0.0) / PI;           // face das células, difusa
float Ispec = nv > 0.0 ? A_ARR * Fs * D * 0.25 : 0.0;       // vidro: Fresnel × distribuição de Beckmann
float Ibus = RHO_BUS * (A_BUS / PI) * sphereLambert(nv);    // corpo
vec3 E = uEsun * (Ts * Isun + Ies) * Tv * uMitig / (dm * dm);   // sombra, luz da Terra, extinção, distância
```

The code comments are in Portuguese: argument of latitude; cosine of the phase angle; cell side, diffuse; glass: Fresnel × Beckmann distribution; bus; shadow, earthshine, extinction, range.

Naked-eye limiting magnitude from the sky brightness in the direction of the satellite:

```glsl
float sb = -2.5 * log10f(skyLum * 2.35e-11 / 1.8504) - 26.74;            // mag/arcsec²
float nelm = 7.93 - 5.0 * log10f(pow(10.0, 4.316 - sb / 5.0) + 1.0);
```

This is the relation of Schaefer (1990). With the threshold of Crumey (2014) in its place and a field factor of 1.4 to 2.4, the 2040 count changes by −7% to +9% (−2% with the typical value, 2), and the fraction of stars hidden by the light of the satellites at the peak falls from 24% to 13% to 14% (`analysis/crumey_limit.py`).

## References

- FCC, order DA 26-1273 (Starmind): https://docs.fcc.gov/public/attachments/DA-26-1273A1.txt
- SpaceX, letter to the FCC of 29 May 2026 (orbital table with maxima per shell, and planes): https://api-prod.fcc.gov/icfs-attachment/exp/api/v1/52755717cf894b1068ecb8a42f851ce9
- Starmind (satellite): https://en.wikipedia.org/wiki/Starmind_(satellite)
- Official AI1 page (span, height, solar array and radiator): https://www.spacex.com/spacexsi/starmind
- Other descriptions of the AI1: https://www.notebookcheck.net/SpaceX-lists-AI1-satellite-cooling-specs-for-Starmind-data-center-in-space.1340218.0.html and https://optimusk.blog/blog/starmind-satellite-specs/
- FCC authorisation: https://siliconangle.com/2026/11/25/fcc-clears-spacex-to-put-up-to-1-million-starmind-data-centers-in-space/
- Measured reflection of Starlink surfaces (laboratory BRDF): Fankhauser, Tyson and Askari (2023), *Satellite Optical Brightness*, https://arxiv.org/abs/2305.11123
- Photometry of Starlink V2 Mini (Mallama et al.): https://arxiv.org/pdf/2306.06657 and https://www.arxiv.org/pdf/2309.14152
- Starlink brightness mitigation: https://starlink.com/public-files/Gen2StarlinkSatellites.pdf
- Atmospheric scattering: Bruneton (2017); Hillaire (2020), *A Scalable and Production Ready Sky and Atmosphere Rendering Technique*
- Rayleigh optical depth: Bodhaine et al. (1999), *On Rayleigh Optical Depth Calculations*
- Air density: *U.S. Standard Atmosphere, 1976*
- Refractivity of air: Edlén (1966), *The Refractive Index of Air*
- Twilight sky brightness: Patat, Ugolnikov & Postylyakov (2006), *UBVRI twilight sky brightness at ESO-Paranal*, https://arxiv.org/abs/astro-ph/0604128; Koomen et al. (1952), https://doi.org/10.1364/JOSA.42.000353
- Night-sky brightness and its components: Benn & Ellison (1998), https://arxiv.org/abs/astro-ph/9909153; Patat (2003), https://arxiv.org/abs/astro-ph/0301115; Patat (2008), https://arxiv.org/abs/0801.2270; Krisciunas (1997), https://arxiv.org/abs/astro-ph/9706111; Krisciunas et al. (2007), https://arxiv.org/abs/0705.1153
- Zodiacal light: Levasseur-Regourd & Dumont (1980)
- Stars: Hoffleit & Warren (1991), *Yale Bright Star Catalogue*, 5th edition (CDS V/50)
- Terrain: NASA SRTM (SRTMGL1), public copy at https://registry.opendata.aws/terrain-tiles/
- Sea-surface roughness: Cox and Munk (1954)

## Licences

- **Code** (`Starmind.html`, `css/`, `js/` except `js/vendor/`, `analysis/` scripts, `render/`, `tools/`, figure scripts in `paper/en/figures/`): MIT, see [`LICENSE`](LICENSE).
- **Manuscript, figures produced by the simulation, and result files** (`paper/`, `images/`, `analysis/results/`): Creative Commons Attribution 4.0 International (CC BY 4.0), see [`LICENSE-CC-BY-4.0.txt`](LICENSE-CC-BY-4.0.txt).
- **Third-party material**, each under its own licence:
  - Textures in `textures/`: Solar System Scope, CC BY 4.0, from NASA Blue Marble and Black Marble. The credit appears in the interface and at the end of the video.
  - Terrain in `textures/terrain.js`: NASA SRTM, public domain.
  - Stars in `js/data/stars.js`: Yale Bright Star Catalogue (Hoffleit & Warren 1991), distributed by the CDS.
  - Typefaces in `js/fonts.js`: Rajdhani (Indian Type Foundry) and Inter (Rasmus Andersson), SIL Open Font License 1.1 (`js/LICENSE-fonts-OFL.txt`).
  - mp4-muxer and webm-muxer (Vanilagy), MIT licence (`js/vendor/`).
  - `analysis/starlink/data/`: Starlink photometry and laboratory BRDFs of Fankhauser, Tyson & Askari (2023), MIT (`analysis/starlink/data/LICENSE-satellite-optical-brightness.txt`).
  - `paper/en/openjournal.cls`: class of The Open Journal of Astrophysics, LPPL.
  - Figure 2 of the Portuguese manuscript reproduces two official SpaceX images under CC BY-NC, as stated in its caption (`paper/pt/figures/image-4d97a570-347d.jpg` and `paper/pt/figures/image-c9cdd357-2605.jpg`); they are not covered by the licences above.

## Limitations

- Real terrain only at the Chapada dos Veadeiros; at other sites the terrain is procedural.
- The air does not include smoke from fires, common in the Cerrado in August and September, which would reduce the counts.
- The satellite light scattered by the atmosphere is computed in a plane-parallel atmosphere, with the light grouped in cells of 5.6°. Near the horizon the approximation is coarser.
- No planets. Refraction enters only the Earth's shadow on the satellites: the Sun and the stars near the horizon are not raised by it. The stars have no proper motion.
- The Earth's shadow uses a clean, cloudless atmosphere. High clouds at the terminator would make the edge of the shadow darker.
- Zodiacal light within 90° of the Sun by an analytical approximation, with an uncertainty of tens of per cent.
- The naked-eye counts depend on the reflectance of the array, an estimated value: the brightness is proportional to it.
- The 3D shape of nearby satellites has proportions deduced from the published figures and the bus as a cube, without shadows cast by one part on another.
- The count treats each satellite as a stationary point. It does not model the greater ease of perceiving moving points, or the difficulty of separating points that are very close together.

## Status and use of artificial intelligence

The manuscript has not been submitted to a journal and has not been peer reviewed. The code of the simulation, the analyses, the figures and the text were produced with artificial intelligence models from Anthropic (Claude Opus 5.5 and Claude Fable 5.2, through Claude Code), under the direction and review of the author, who is fully responsible for the content. AI models can make errors of calculation, programming and interpretation. The results went through the checks described in Section 3 of the manuscript, but not through independent review, and should be read as estimates conditional on the assumptions listed in its Appendix A.

Corrections and independent checks are welcome: please open an issue.

## How to cite

Paper: Pallotta P., 2026, *One million satellites in the night sky: a physical simulation of the naked-eye visibility of the Starmind constellation*, arXiv:2612.18584, [https://arxiv.org/abs/2612.18584](https://arxiv.org/abs/2612.18584).

Simulation, code and data archived on Zenodo: [doi:10.5281/zenodo.25068211](https://doi.org/10.5281/zenodo.25068211) (all versions; each release also has its own DOI on that page). Citation metadata in [`CITATION.cff`](CITATION.cff).
