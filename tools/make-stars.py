"""Generates js/data/stars.js from the Yale Bright Star Catalogue, 5th edition (BSC5).

Source: Hoffleit & Warren (1991), CDS catalogue V/50. File bsc5.dat (or bsc5.dat.gz):
    http://tdc-www.harvard.edu/catalogs/bsc5.dat.gz
    https://cdsarc.cds.unistra.fr/ftp/cats/V/50/catalog.gz

Usage:
    python make-stars.py path/to/bsc5.dat.gz

Output: flat list [RA (deg), Dec (deg), V (mag), B-V] per star, equinox J2000.
The 14 entries without a position (novae and objects removed from the catalogue) are left out.
"""
import gzip
import sys
from pathlib import Path

src = Path(sys.argv[1])
raw = gzip.open(src, "rb").read() if src.suffix == ".gz" else src.read_bytes()
linhas = raw.decode("latin-1").splitlines()

estrelas = []
for ln in linhas:
    ln = ln.ljust(197)
    try:
        # columns (1 = first): 76-83 RA J2000 (h m s), 84-90 Dec J2000 (sign ° ' "), 103-107 V, 110-114 B-V
        ra = (int(ln[75:77]) + int(ln[77:79]) / 60 + float(ln[79:83]) / 3600) * 15
        dec = int(ln[84:86]) + int(ln[86:88]) / 60 + int(ln[88:90]) / 3600
        if ln[83] == "-":
            dec = -dec
        v = float(ln[102:107])
    except ValueError:
        continue
    try:
        bv = float(ln[109:114])
    except ValueError:
        bv = 0.6   # no colour index: solar hue
    estrelas.append((v, ra, dec, bv))

estrelas.sort()   # from brightest to faintest
out = Path(__file__).resolve().parent.parent / "js" / "data" / "stars.js"
out.parent.mkdir(parents=True, exist_ok=True)
partes = [f"{ra:.4f},{dec:.4f},{v:.2f},{bv:.2f}" for v, ra, dec, bv in estrelas]
texto = [
    "/* stars.js — GERADO por tools/make-stars.py. Não editar à mão.",
    " * Yale Bright Star Catalogue, 5ª edição (Hoffleit & Warren 1991, CDS V/50).",
    f" * {len(estrelas)} estrelas, da mais brilhante para a mais fraca (V até {estrelas[-1][0]:.2f}).",
    " * Lista plana: ascensão reta e declinação J2000 (graus), magnitude V, índice de cor B-V. */",
    "window.STARMIND_ESTRELAS = [",
]
for i in range(0, len(partes), 8):
    texto.append(",".join(partes[i:i + 8]) + ",")
texto.append("];")
out.write_text("\n".join(texto) + "\n", encoding="utf-8")
print(f"ok: {out} ({len(estrelas)} estrelas, V de {estrelas[0][0]:.2f} a {estrelas[-1][0]:.2f})")
for nome, n in (("V <= 6.0", sum(1 for e in estrelas if e[0] <= 6.0)), ("V <= 6.5", sum(1 for e in estrelas if e[0] <= 6.5))):
    print(f"  {nome}: {n}")
