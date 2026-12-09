# Starmind analyses

Portuguese version: [README.pt.md](README.pt.md).

Scripts that produce the numbers of the paper "One million satellites in the night sky" ("Um milhão de satélites no céu noturno") from `Starmind.html`, and the results of the last run. They are used to redo the tables after any change to the model.

`Starmind.html` is not modified. Each script opens the simulation in headless Edge, asks for the counts and writes the result to `results/`.

## Requirements

- Windows with Microsoft Edge and a graphics card with WebGL2.
- Python 3 with the `websockets` and `numpy` packages (`pip install websockets numpy`).

## Usage

Open a terminal in this folder and run the desired script, one at a time:

```
python reference.py
```

Two scripts at the same time do not work: they all use the same Edge debugging port (9333).

## What each script produces

Table, figure and section numbers in the "In the paper" column refer to the Portuguese manuscript (`paper/pt/`), which is the reference version. The English version (`paper/en/`) is shorter and has different table and figure numbers, and some Methods sections differ (see [`paper/README.md`](../paper/README.md)); Sections 3.1 to 3.3, 4.1 to 4.7, 5.1 and 5.2 have the same numbers in both, and the Portuguese Sections 5.2.1 to 5.2.5 correspond to the paragraphs *Constellation*, *Surfaces*, *Orientation*, *Observer and sky* and *Joint uncertainty* of Section 5.2 in the English version.

| Script | In the paper | Result | Time |
|---|---|---|---|
| `reference.py` | Table 3 (scenes), Table 8 (sky background), Figure 8 (whole night), Sections 2.3 and 4.2 | `reference.json`, `night_2040.csv` | 2 min |
| `sky_off_zenith.py` | Section 3.1 and three rows of Table 15 (sky background away from the zenith compared with Koomen et al., 1952; count with the background 0.3, 0.6 and 0.8 magnitude brighter below 30°) | `sky_off_zenith.json` | 5 min |
| `grid.py` | Table 5 and Figure 11 (four latitudes and three times of year) | `grid.json`, `grid_latitudes.csv` | 3 min |
| `coverage.py` | Table 6, Figure 12 and Section 4.4 (latitudes from 80° S to 80° N, longitudes, random draws of the satellites, all planes at 18:00 or at 06:00) | `coverage.json` | 8 min |
| `stars.py` | Table 9 (satellites and stars by the same criterion) | `stars.json` | 30 s |
| `scenarios.py` | Table 10 (conditions of Boley, Lawler and Rein) and Section 5.2 (sphere, and array 20° off the Sun) | `scenarios.json` | 4 min |
| `boley_difference.py` | Table 11 and Section 4.7 (where the difference from Boley, Lawler and Rein comes from: extinction, Sun-synchronous shell 4, exact nodes, cylindrical shadow) | `boley_difference.json` | 5 min |
| `planes.py` | Tables 4, 7 and 12, Figure 8 and Sections 4.1, 4.5 and 5.2.1 (three plane scenarios, shell 4, spread of the nodes, count per shell, random draw of the planes, fixed magnitude cut) | `planes.json` | 15 min |
| `uncertainty.py` | Table 16 and Section 5.2.5 (assumptions varied jointly: planes, shell 4 and three levels of satellite and observer; cubic bus) | `uncertainty.json` | 9 min |
| `rear_side_and_shell4.py` | Sections 4.5, 5.2.1, 5.2.2 and 5.2.5; whole-plane rows of Table 12, translucent-array rows of Table 13 and last column of Table 16 (light transmitted through the array; shell 4 as whole planes, hour by hour; count per shell with the 2038 dawn) | `rear_side_and_shell4.json` | 12 min |
| `scattered_light.py` | Section 3.3, Section 5.1 and four rows of Table 15 (test of the module for the scattered light of the satellites: full Moon as the source, against the full atmosphere model and the formula of Krisciunas and Schaefer, 1991; the same formula applied to the map of direct satellite light; the satellite of Hainaut, 2026, with the Sun at −21°; counts and stars with the scattered light multiplied by 0.5, 1.5 and 2, and with single scattering only) | `scattered_light.json` | 25 min |
| `scattered_light_low.py` | Section 3.3 (the same test with the full Moon at 20°, 15° and 12° elevation and directions down to 10°) | `scattered_light_low.json` | 2 min |
| `same_night.py` | Section 4.1 (the populations of 2035, 2038 and 2040 counted on 7 August of their year, with the Moon switched off, in total and per shell) | `same_night.json` | 6 min |
| `sky_at_measurement_site.py` | Section 3.1 (sky background at the zenith recomputed at the altitude and latitude of Paranal, with no light pollution) | `sky_at_measurement_site.json` | 3 min |
| `scattering_convergence.py` | Section 3.1 (zenith of the Chapada with 64 to 2,304 directions in the multiple-scattering integral) | `scattering_convergence.json` | 4 min |
| `hecht_limit.py` | Section 5.2.4 and one row of Table 15 (Equation 6 with the sky-background constant as Crumey, 2014, transcribes the formula of Hecht, 1947) | `hecht_limit.json` | 3 min |
| `crumey_limit.py` | Section 5.2.4 and three rows of Table 15 (limit of the eye from the model of Crumey, 2014, in place of Equation 6: curves, scenes and stars) | `crumey_limit.json` | 5 min |
| `diffuse_brightness.py` | Section 5.1 (direct light of the satellites spread over the sky, the quantity of Jangid et al., 2026, against the light scattered in the atmosphere, through the 2040 dusk; AI1, 160 m² sphere, and a satellite approximating that of those authors) | `diffuse_brightness.json` | 2 min |
| `sensitivity.py` | Tables 13, 14 and 15 (one assumption changed at a time) | `sensitivity.json` | 8 min |
| `shells.py` | Section 4.4 (dusk and dawn, per orbital shell) | `shells.json` | 1 min |
| `starlink/validation.py` | Table 2 and Section 3.2 (brightness model against photometry of Starlink v1.5) | `starlink_validation.json` | 5 s |
| `starlink_materials.py` | Section 5.2.2 and three rows of Table 13 (AI1 with the albedos of Starlink v1.5) | `starlink_materials.json` | 2 min |
| `reflection_pointing.py` | Sections 5.2.2 and 5.2.3, two rows of Table 13 and six of Table 14 (array with the laboratory curve; pointing error per satellite) | `reflection_pointing.json` | 8 min |

## Validation with Starlink v1.5

`starlink/validation.py` does not use the browser: it is a Python calculation (`numpy` only) that applies the reflection law of `Starmind.html` (function `satPhot`) to 1,173 published observations of Starlink v1.5 satellites.

- **Data:** folder `starlink/data/`, copied from the public repository of Fankhauser, Tyson and Askari (2023), [satellite-optical-brightness](https://github.com/Forrest-Fankhauser/satellite-optical-brightness), under the MIT licence (file `LICENSE-satellite-optical-brightness.txt`). Their paper is the one in The Astronomical Journal, 166, 59.
- **Check of the implementation:** the script reproduces the three results that the authors publish for the same data (fitted sphere, model with laboratory curves, and fitted Phong model). If one of these numbers changes, the error is in this script.
- **If the reflection law of `Starmind.html` changes** (`satPhot`), the functions `placa_lambert`, `vidro` and `modelo_starmind` in `starlink/validation.py` (Lambertian plate, glass, Starmind model) must be updated by hand: they are a copy of the formulas, not a reading of the HTML.

## How the variants are made

The model variants (another albedo, another pointing, count by magnitude or by shell) are in `variants.py`. Each one replaces a piece of text of `Starmind.html`, writes the result to `Starmind/_analysis_tmp.html`, runs it and deletes the file.

The piece to be replaced must occur exactly once. If `Starmind.html` changes and the piece no longer exists, the script stops with the message "Âncora encontrada 0 vezes" ("Anchor found 0 times") and shows the text it looked for. In that case, update the variant in `variants.py`.

## Files

| File | Content |
|---|---|
| `common.py` | Opens Edge, waits for the simulation to be ready, evaluates the JavaScript script and closes Edge |
| `variants.py` | Model variants by text replacement |
| `ks91.py` | Empirical formula of Krisciunas and Schaefer (1991), used by the two scattered-light scripts |
| `js/count.js` | Counts for the ground scenes of the video script |
| `js/sky_background.js` | Sky background in S10, with and without the light of the satellites |
| `js/night.js` | Count every 3 minutes on the reference night |
| `js/grid.js` | Count every 5 minutes, over 24 hours, at a list of latitudes and at three times of year |
| `js/boley.js` | Count at 30° S, in June, between 17:30 and 19:00 solar time |
| `js/stars.js` | Stars visible by the same criterion as the satellites |
| `js/site.js` | Dusk and dawn peaks with and without light pollution and terrain |
| `js/shells.js` | Visible satellites per orbital shell; option to tie the planes to the true Sun |
| `js/transition.js` | Satellites in the transition zone of the Earth's shadow |
| `js/direct_light.js` | Summed direct light of the satellites by elevation band |
| `js/scattered_moon.js` | Full Moon as the only source: sky brightness from the full atmosphere model and from the module for the scattered light of the satellites |
| `js/scattered_map.js` | Map of the direct light of the satellites per sky cell, scattered light from the module, natural sky and count by magnitude, with the Sun at −14° and at −21° |
| `js/sky_zenith_site.js` | Zenith sky brightness through twilight and at midnight, without satellites, at any site |
| `js/direct_light_night.js` | Summed direct light and scattered light of the satellites through the 2040 dusk, with the natural sky |
| `sky_off_zenith.py`, `js/sky_off_zenith.js` | Sky brightness in several directions, compared with the twilight measurements |
| `data/koomen_1952.py` | Tables I and II of Koomen et al. (1952), transcribed by hand from the paper |
| `starlink/validation.py` | Reflection law applied to the Starlink v1.5 observations |
| `starlink/data/` | Published observations and laboratory reflection curves (MIT licence) |
| `starlink_materials.py` | Count of the AI1 with the albedos of Starlink v1.5 |
| `reflection_pointing.py` | Count of the AI1 with the laboratory reflection curve on the array and with a pointing error per satellite |
| `results/` | Output of the last run of each script |

## Caveats when comparing with the paper

- **The counts fluctuate by about 1% from one minute to the next.** A script that counts at an instant a few seconds different gives a slightly different value. Example: the scene "2040, amanhecer" ("2040, dawn") gives 22,543 in `reference.py` and 22,557 in `stars.py`, which counts 7 seconds later.
- **The scenes come from the video script.** `count.js` uses the central instant of each scene. If the duration or the order of the scenes changes in `Starmind.html`, the instant changes and so does the count, within that fluctuation.
- **The constellation is fixed.** The seed is the same in every run; rerunning a script without changing `Starmind.html` gives exactly the same numbers.

## What is not here

- The scripts that generated the images of the paper (Figures 3, 5, 7, 8, 10, 11 and 13).
- The digitised measurement points from the literature used in Figure 5 (validation of the sky background).
