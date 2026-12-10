"""Builds the arXiv source package of the English paper and test-compiles it the way arXiv does.

Usage:  python make_arxiv.py            writes dist/starmind-arxiv.tar.gz, checks it and keeps the
                                        resulting PDF as dist/starmind-arxiv-test.pdf
        python make_arxiv.py --no-test  only writes the package

The package holds what arXiv needs and nothing else: starmind.tex and the files it \\input's, the
bibliography already processed (starmind.bbl: arXiv does not run BibTeX), the class (openjournal.cls is
not in TeX Live) and the figures the text includes, in figures/. Scripts, refs.bib and the PDF stay out.

The test unpacks the package in an empty folder and runs pdflatex three times, without bibtex, as arXiv
does; it fails on any LaTeX error, undefined reference or citation, or missing figure. It needs pdflatex
on the PATH and the revtex4-1 class, which TeX Live (arXiv) has and MiKTeX may lack: set REVTEX41_DIR to a
folder with revtex4-1.cls, aps4-1.rtx, aps10pt4-1.rtx and revsymb4-1.sty to use those files in the test
only (they never go into the package).
"""
import os
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

AQUI = Path(__file__).resolve().parent
PRINCIPAL = "starmind"
SAIDA = AQUI / "dist" / "starmind-arxiv.tar.gz"


def arquivos():
    tex = (AQUI / f"{PRINCIPAL}.tex").read_text(encoding="utf-8")
    sem_coment = re.sub(r"(?<!\\)%.*", "", tex)
    entradas = re.findall(r"\\input\{([^}]+)\}", sem_coment)
    lista = [f"{PRINCIPAL}.tex", f"{PRINCIPAL}.bbl", "openjournal.cls"] + [e if e.endswith(".tex") else e + ".tex" for e in entradas]
    textos = sem_coment + "".join(re.sub(r"(?<!\\)%.*", "", (AQUI / f).read_text(encoding="utf-8")) for f in lista[3:])
    figuras = sorted(set(re.findall(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}", textos)))
    lista += ["figures/" + f for f in figuras]
    faltando = [f for f in lista if not (AQUI / f).is_file()]
    if faltando:
        sys.exit(f"missing files: {faltando}")
    return lista


def empacotar(lista):
    SAIDA.parent.mkdir(exist_ok=True)
    with tarfile.open(SAIDA, "w:gz") as tar:
        for f in lista:
            info = tar.gettarinfo(AQUI / f, arcname=f)
            info.uid = info.gid = 0
            info.uname = info.gname = ""
            info.mtime = 0
            with open(AQUI / f, "rb") as fh:
                tar.addfile(info, fh)
    print(f"{SAIDA} ({SAIDA.stat().st_size / 1e6:.2f} MB, {len(lista)} files)")


def testar():
    with tempfile.TemporaryDirectory() as d:
        with tarfile.open(SAIDA) as tar:
            tar.extractall(d, filter="data")
        rev = os.environ.get("REVTEX41_DIR")
        if rev:
            for f in Path(rev).glob("*4-1*"):
                shutil.copy(f, d)
        for _ in range(3):
            r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", f"{PRINCIPAL}.tex"],
                               cwd=d, capture_output=True, text=True, encoding="latin-1")
        log = (Path(d) / f"{PRINCIPAL}.log").read_text(encoding="latin-1")
        problemas = [l for l in log.splitlines() if l.startswith("! ") or "undefined" in l or "not found" in l]
        if "revtex4-1.cls" not in log:
            problemas.append("the class did not load revtex4-1 (set REVTEX41_DIR; see the docstring)")
        paginas = re.search(r"Output written on .*\((\d+) pages", log)
        if r.returncode or problemas or not paginas:
            sys.exit("test compile FAILED:\n  " + "\n  ".join(problemas or [log[-2000:]]))
        shutil.copy(Path(d) / f"{PRINCIPAL}.pdf", SAIDA.with_name("starmind-arxiv-test.pdf"))
        print(f"test compile OK: {paginas.group(1)} pages, no errors, no undefined references "
              f"(PDF in {SAIDA.with_name('starmind-arxiv-test.pdf').relative_to(AQUI)})")


if __name__ == "__main__":
    lista = arquivos()
    empacotar(lista)
    if "--no-test" not in sys.argv:
        testar()
