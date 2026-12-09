"""Checks that every number in the English text exists in the consolidated Portuguese version (../pt).

Converts the format (21,337 -> 21.337; 0.21 -> 0,21) and lists the numbers with no match, which are
transcription errors or new numbers (dates, page measurements).   python check_numbers.py
"""
import re, sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
AQUI = Path(__file__).resolve().parent
pt = (AQUI.parent / "pt" / "starmind-paper-pt.md").read_text(encoding="utf-8").replace("\u2212", "-").replace("\\", "")
numeros_pt = set(re.findall(r"\d+(?:\.\d{3})+(?:,\d+)?|\d+,\d+|\d+", pt))
# "93 mil" in Portuguese may appear as 93,000 in English; "2,5 mil" as 2,500
for inteiro, decimal in re.findall(r"\b(\d+)(?:,(\d+))? mil\b", pt):
    numeros_pt.add(f"{inteiro}.{(decimal + '000')[:3]}")

faltam = {}
for f in sorted(AQUI.glob("*.tex")):
    s = re.sub(r"(?<!\\)%.*", "", f.read_text(encoding="utf-8"))
    # the preamble of the main file is layout (penalties, spacing), not text of the paper
    s = s.split("\\begin{document}", 1)[-1]
    s = re.sub(r"\\(label|ref|cite[a-z]*|includegraphics(\[[^\]]*\])?|input|begin|end)\{[^}]*\}", " ", s)
    s = re.sub(r"p\{[\d.]+cm\}|\d+(\.\d+)?\\textwidth|\[\d+pt\]|trim=[\d ]+", " ", s)
    # not numbers of the work: addresses, repository revision hash and licence version
    s = re.sub(r"\\(url|nolinkurl|texttt)\{[^}]*\}|CC BY(-[A-Z]+)* \d\.\d", " ", s)
    for tok in re.findall(r"\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+\.\d+|\d+", s):
        if re.fullmatch(r"\d{1,3}(?:,\d{3})+(?:\.\d+)?", tok):
            p = tok.replace(",", "#").replace(".", ",").replace("#", ".")
        elif "." in tok:
            p = tok.replace(".", ",")
        else:
            p = tok
        alternativas = {p, p.replace(".", "")}
        if len(p) == 4 and p.isdigit():
            alternativas.add(p[0] + "." + p[1:])     # 1002 in English, 1.002 in Portuguese
        if not (alternativas & numeros_pt):
            faltam.setdefault(f.name, []).append(tok)

for nome, lista in faltam.items():
    print(nome, sorted(set(lista), key=lista.index))
print("números sem correspondência:", sum(len(set(v)) for v in faltam.values()))
