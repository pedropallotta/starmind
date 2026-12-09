"""Confere se cada número do texto em inglês existe na versão consolidada em português (../pt).

Converte o formato (21,337 -> 21.337; 0.21 -> 0,21) e lista os números sem correspondência, que são
erros de transcrição ou números novos (datas, medidas de página).   python conferir_numeros.py
"""
import re, sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
AQUI = Path(__file__).resolve().parent
pt = (AQUI.parent / "pt" / "starmind-artigo-pt.md").read_text(encoding="utf-8").replace("\u2212", "-").replace("\\", "")
numeros_pt = set(re.findall(r"\d+(?:\.\d{3})+(?:,\d+)?|\d+,\d+|\d+", pt))
# "93 mil" em português pode aparecer como 93,000 em inglês; "2,5 mil", como 2,500
for inteiro, decimal in re.findall(r"\b(\d+)(?:,(\d+))? mil\b", pt):
    numeros_pt.add(f"{inteiro}.{(decimal + '000')[:3]}")

faltam = {}
for f in sorted(AQUI.glob("*.tex")):
    s = re.sub(r"(?<!\\)%.*", "", f.read_text(encoding="utf-8"))
    # o preâmbulo do arquivo principal é diagramação (penalidades, espaçamentos), não texto do artigo
    s = s.split("\\begin{document}", 1)[-1]
    s = re.sub(r"\\(label|ref|cite[a-z]*|includegraphics(\[[^\]]*\])?|input|begin|end)\{[^}]*\}", " ", s)
    s = re.sub(r"p\{[\d.]+cm\}|\d+(\.\d+)?\\textwidth|\[\d+pt\]|trim=[\d ]+", " ", s)
    # não são números do trabalho: endereços, código da revisão do repositório e versão de licença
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
            alternativas.add(p[0] + "." + p[1:])     # 1002 em inglês, 1.002 em português
        if not (alternativas & numeros_pt):
            faltam.setdefault(f.name, []).append(tok)

for nome, lista in faltam.items():
    print(nome, sorted(set(lista), key=lista.index))
print("números sem correspondência:", sum(len(set(v)) for v in faltam.values()))
