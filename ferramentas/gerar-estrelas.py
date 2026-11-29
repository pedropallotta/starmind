"""Gera js/dados/estrelas.js a partir do Yale Bright Star Catalogue, 5ª edição (BSC5).

Fonte: Hoffleit & Warren (1991), catálogo V/50 do CDS. Arquivo bsc5.dat (ou bsc5.dat.gz):
    http://tdc-www.harvard.edu/catalogs/bsc5.dat.gz
    https://cdsarc.cds.unistra.fr/ftp/cats/V/50/catalog.gz

Uso:
    python gerar-estrelas.py caminho/para/bsc5.dat.gz

Saída: lista plana [AR (graus), Dec (graus), V (mag), B-V] por estrela, equinócio J2000.
As 14 entradas sem posição (novas e objetos removidos do catálogo) ficam de fora.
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
        # colunas (1 = primeira): 76-83 AR J2000 (h m s), 84-90 Dec J2000 (sinal ° ' "), 103-107 V, 110-114 B-V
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
        bv = 0.6   # sem índice de cor: tom solar
    estrelas.append((v, ra, dec, bv))

estrelas.sort()   # das mais brilhantes para as mais fracas
out = Path(__file__).resolve().parent.parent / "js" / "dados" / "estrelas.js"
out.parent.mkdir(parents=True, exist_ok=True)
partes = [f"{ra:.4f},{dec:.4f},{v:.2f},{bv:.2f}" for v, ra, dec, bv in estrelas]
texto = [
    "/* estrelas.js — GERADO por ferramentas/gerar-estrelas.py. Não editar à mão.",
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
