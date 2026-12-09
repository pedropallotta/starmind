"""Generates textures/terrain.js: real terrain around the observer, from NASA SRTM (1 arcsecond, ~30 m).

Data source: NASA SRTM (SRTMGL1), distributed as 1° × 1° .hgt files (3601 × 3601, int16 big-endian).
Public copy without login (Terrain Tiles, "skadi"):
    https://s3.amazonaws.com/elevation-tiles-prod/skadi/S15/S15W048.hgt.gz
For Chapada dos Veadeiros there are six files: S14 and S15 × W047, W048 and W049.

Usage:
    python make-terrain.py folder/with/the/hgt.gz [lat lon]

Output: two elevation maps centred on the observer, in a local projection (x = east, y = north, in km):
    longe (far): ±96 km, 1024 × 1024 (188 m per point)  — horizon silhouette
    perto (near): ±12 km, 1024 × 1024 (23 m per point)  — nearby terrain
Each map is a PNG with the elevation in decimetres in 16 bits (R = high byte, G = low byte).
Bilinear interpolation of R and G separately gives the exact bilinear interpolation of the elevation.
"""
import base64
import gzip
import io
import math
import sys
from pathlib import Path

import numpy as np
from PIL import Image

pasta = Path(sys.argv[1])
LAT = float(sys.argv[2]) if len(sys.argv) > 3 else -14.13
LON = float(sys.argv[3]) if len(sys.argv) > 3 else -47.51
R = 6371.0   # km, the same mean radius as the render
N = 1024
NIVEIS = (("longe", 96.0), ("perto", 12.0))

tiles = {}
def tile(lat_i, lon_i):
    key = (lat_i, lon_i)
    if key not in tiles:
        nome = f"{'S' if lat_i < 0 else 'N'}{abs(lat_i):02d}{'W' if lon_i < 0 else 'E'}{abs(lon_i):03d}.hgt"
        f = pasta / (nome + ".gz")
        if f.exists():
            raw = gzip.open(f, "rb").read()
        elif (pasta / nome).exists():
            raw = (pasta / nome).read_bytes()
        else:
            raise SystemExit(f"falta o arquivo {nome}(.gz) em {pasta}")
        a = np.frombuffer(raw, dtype=">i2").reshape(3601, 3601).astype(np.float32)
        a[a < -1000] = np.nan   # SRTM voids
        tiles[key] = a
    return tiles[key]

def altitude(lat, lon):
    """Elevation (m) by bilinear interpolation; lat/lon are arrays in degrees."""
    out = np.zeros(lat.shape, dtype=np.float32)
    li = np.floor(lat).astype(int); lo = np.floor(lon).astype(int)
    for la_i in np.unique(li):
        for lo_i in np.unique(lo):
            m = (li == la_i) & (lo == lo_i)
            if not m.any():
                continue
            t = tile(int(la_i), int(lo_i))
            # row 0 = north edge of the file
            r = (la_i + 1 - lat[m]) * 3600.0
            c = (lon[m] - lo_i) * 3600.0
            r0 = np.clip(np.floor(r).astype(int), 0, 3599); c0 = np.clip(np.floor(c).astype(int), 0, 3599)
            fr = r - r0; fc = c - c0
            v = (t[r0, c0] * (1 - fr) * (1 - fc) + t[r0, c0 + 1] * (1 - fr) * fc
                 + t[r0 + 1, c0] * fr * (1 - fc) + t[r0 + 1, c0 + 1] * fr * fc)
            out[m] = v
    return out

def mapa(meio_km):
    # centre of each grid point; row 0 = north (like the image); column 0 = west
    eixo = (np.arange(N) + 0.5) / N * 2 - 1
    x, y = np.meshgrid(eixo * meio_km, -eixo * meio_km)
    # destination point on the sphere: distance s and azimuth from the observer
    s = np.hypot(x, y) / R
    az = np.arctan2(x, y)
    la0 = math.radians(LAT)
    lat = np.arcsin(np.sin(la0) * np.cos(s) + np.cos(la0) * np.sin(s) * np.cos(az))
    lon = math.radians(LON) + np.arctan2(np.sin(az) * np.sin(s) * np.cos(la0), np.cos(s) - np.sin(la0) * np.sin(lat))
    h = altitude(np.degrees(lat), np.degrees(lon))
    if np.isnan(h).any():
        h = np.where(np.isnan(h), np.nanmedian(h), h)
    return np.clip(h, 0, 6553.0)

def png(h):
    q = np.round(h * 10).astype(np.uint16)
    rgb = np.zeros((N, N, 3), dtype=np.uint8)
    rgb[..., 0] = q >> 8
    rgb[..., 1] = q & 255
    buf = io.BytesIO()
    Image.fromarray(rgb, "RGB").save(buf, "PNG", optimize=True)
    return buf.getvalue()

h0 = float(altitude(np.array([[LAT]]), np.array([[LON]]))[0, 0])
linhas = [
    "/* terrain.js — GERADO por tools/make-terrain.py. Não editar à mão.",
    " * Relevo real em volta do observador: NASA SRTM (SRTMGL1, 1 segundo de arco), domínio público.",
    " * Mapas em projeção local (x leste, y norte), altitude em decímetros: R = byte alto, G = byte baixo. */",
    "window.STARMIND_RELEVO = {",
    f"  lat: {LAT}, lon: {LON}, h0: {h0:.1f},   // altitude do terreno no observador (m)",
]
for nome, meio in NIVEIS:
    h = mapa(meio)
    dados = png(h)
    linhas.append(f'  {nome}: {{ meio: {meio}, n: {N}, min: {h.min():.0f}, max: {h.max():.0f}, src: "data:image/png;base64,{base64.b64encode(dados).decode("ascii")}" }},')
    print(f"{nome}: ±{meio} km, altitude de {h.min():.0f} a {h.max():.0f} m, PNG de {len(dados) / 1024:.0f} KB")
    Image.fromarray(np.clip((h - h.min()) / max(1.0, h.max() - h.min()) * 255, 0, 255).astype(np.uint8), "L").save(pasta / f"previa_{nome}.png")
linhas.append("};")
out = Path(__file__).resolve().parent.parent / "textures" / "terrain.js"
out.write_text("\n".join(linhas) + "\n", encoding="utf-8")
print(f"ok: {out} (observador a {h0:.0f} m)")
