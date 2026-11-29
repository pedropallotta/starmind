"""Gera tex/texturas.js: as texturas JPG embutidas em base64 num script clássico.

Pelo file:// o navegador não deixa o WebGL usar imagens carregadas de arquivos (bloqueio de origem).
Imagens em data: URI não têm essa restrição, e um <script src> clássico carrega pelo file://.
Rodar de novo sempre que um JPG desta pasta mudar:

    python gerar-texturas.py
"""
import base64
from pathlib import Path

DIR = Path(__file__).resolve().parent
NOMES = ["day", "night", "clouds", "water"]

linhas = [
    "/* texturas.js — GERADO por gerar-texturas.py a partir dos JPG desta pasta. Não editar à mão.",
    " * Solar System Scope, CC BY 4.0, a partir de NASA Blue Marble e Black Marble. */",
    "window.STARMIND_TEX = {",
]
for n in NOMES:
    b64 = base64.b64encode((DIR / f"{n}.jpg").read_bytes()).decode("ascii")
    linhas.append(f'  {n}: "data:image/jpeg;base64,{b64}",')
linhas.append("};")
(DIR / "texturas.js").write_text("\n".join(linhas) + "\n", encoding="utf-8")
print("ok:", DIR / "texturas.js")
