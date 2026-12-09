"""Generates textures/textures.js: the JPG textures embedded in base64 in a classic script.

Over file:// the browser does not let WebGL use images loaded from files (origin restriction).
Images in data: URIs do not have this restriction, and a classic <script src> loads over file://.
Run again whenever a JPG in this folder changes:

    python make-textures.py
"""
import base64
from pathlib import Path

DIR = Path(__file__).resolve().parent
NOMES = ["day", "night", "clouds", "water"]

linhas = [
    "/* textures.js — GERADO por make-textures.py a partir dos JPG desta pasta. Não editar à mão.",
    " * Solar System Scope, CC BY 4.0, a partir de NASA Blue Marble e Black Marble. */",
    "window.STARMIND_TEX = {",
]
for n in NOMES:
    b64 = base64.b64encode((DIR / f"{n}.jpg").read_bytes()).decode("ascii")
    linhas.append(f'  {n}: "data:image/jpeg;base64,{b64}",')
linhas.append("};")
(DIR / "textures.js").write_text("\n".join(linhas) + "\n", encoding="utf-8")
print("ok:", DIR / "textures.js")
