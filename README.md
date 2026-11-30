# Starmind: naked-eye visibility of a one-million-satellite constellation

Simulation, analysis scripts, results and manuscript of

> Pedro Pallotta, *One million satellites in the night sky: a physical simulation of the naked-eye visibility of the Starmind constellation* (2026, manuscript, not yet submitted or peer reviewed).

Documentação completa em português: [LEIA-ME.md](LEIA-ME.md).

![Simulated sky in 2040, Chapada dos Veadeiros, naked eye](imagens/ceu-2040.jpg)

The work estimates how many satellites of SpaceX's proposed Starmind constellation (up to 1,000,000 satellites, FCC order DA 26-1273) would be visible to the naked eye from a dark tropical site, with no brightness mitigation. For each satellite the simulation computes position, the brightness of each surface, the Earth's shadow and the sky background, which sets the limiting magnitude in each direction.

## What is in this repository

| Path | Content |
|---|---|
| `Starmind.html`, `css/`, `js/`, `tex/` | The simulation: a single WebGL2 page that runs offline, with the textures, the terrain and the star catalogue embedded |
| `analise/` | Scripts that produce every number of the manuscript from `Starmind.html`, and the results of the last run (`analise/resultados/`). [`analise/LEIA-ME.md`](analise/LEIA-ME.md) maps each script to the tables and sections it feeds |
| `artigo/pt/` | Manuscript in Portuguese, the reference version: exports of the working document (Markdown and HTML), its figures, the script that typesets the PDF in the Brazilian ABNT format, and the PDF |
| `artigo/en/` | Manuscript in English (LaTeX, Open Journal of Astrophysics style, with the compiled PDF and the figure scripts) |
| `renderizar/` | Batch video renderer (Node, Playwright and ffmpeg) |
| `ferramentas/`, `imagens/` | Scripts that built the embedded data, and images of the documentation |

## Running the simulation

Open `Starmind.html` in a recent Chromium-based browser (Edge or Chrome) on a machine with a graphics card that supports WebGL2. No server and no internet connection are needed. The first load compiles the shaders and can take a couple of minutes.

## Reproducing the numbers of the manuscript

Requirements: Windows with Microsoft Edge, a graphics card with WebGL2, and Python 3 with `websockets` and `numpy`.

```
cd analise
python referencia.py
```

Each script opens the simulation in headless Edge, asks for the counts and writes a JSON file to `analise/resultados/`. Run one script at a time (they share one debugging port). The simulation is deterministic: the same file gives the same numbers. Model variants (another reflectance, another pointing, and so on) are made by replacing one anchored piece of text of `Starmind.html` in a temporary copy; the versioned file is never changed.

The English PDF is built from `artigo/en/` with LaTeX (`pdflatex`, `bibtex`) or Tectonic; see [`artigo/LEIA-ME.md`](artigo/LEIA-ME.md).

## Status and use of artificial intelligence

The manuscript has not been submitted to a journal and has not been peer reviewed. The code of the simulation, the analyses, the figures and the text were produced with artificial intelligence models from Anthropic (Claude Opus 5.5 and Claude Fable 5.2, through Claude Code), under the direction and review of the author, who is fully responsible for the content. AI models can make errors of calculation, programming and interpretation. The results went through the checks described in Section 3 of the manuscript, but not through independent review, and should be read as estimates conditional on the assumptions listed in its Appendix A.

Corrections and independent checks are welcome: please open an issue.

## How to cite

See [`CITATION.cff`](CITATION.cff).

## Licences

- **Code** (`Starmind.html`, `css/`, `js/` except `js/vendor/`, `analise/` scripts, `renderizar/`, `ferramentas/`, figure scripts in `artigo/en/figuras/`): MIT, see [`LICENSE`](LICENSE).
- **Manuscript, figures produced by the simulation, and result files** (`artigo/`, `imagens/`, `analise/resultados/`): Creative Commons Attribution 4.0 International (CC BY 4.0), see [`LICENSE-CC-BY-4.0.txt`](LICENSE-CC-BY-4.0.txt).
- **Third-party material**, each under its own licence:
  - Earth textures in `tex/`: Solar System Scope, CC BY 4.0, from NASA Blue Marble and Black Marble.
  - Terrain in `tex/relevo.js`: NASA SRTM, public domain.
  - Stars in `js/dados/estrelas.js`: Yale Bright Star Catalogue (Hoffleit & Warren 1991), distributed by the CDS.
  - Fonts in `js/fontes.js`: Rajdhani and Inter, SIL Open Font License 1.1 (`js/LICENSE-fontes-OFL.txt`).
  - `js/vendor/`: mp4-muxer and webm-muxer (Vanilagy), MIT.
  - `analise/starlink/dados/`: Starlink photometry and laboratory BRDFs of Fankhauser, Tyson & Askari (2023), MIT (`LICENSE-satellite-optical-brightness.txt`).
  - `artigo/en/openjournal.cls`: class of The Open Journal of Astrophysics, LPPL.
  - Figure 2 of the Portuguese manuscript reproduces two official SpaceX images under CC BY-NC, as stated in its caption (`artigo/pt/figuras/imagem-4d97a570-347d.jpg` and `imagem-c9cdd357-2605.jpg`); they are not covered by the licences above.
