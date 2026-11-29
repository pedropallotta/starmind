"""Conferência estática dos arquivos .tex (para quando não há LaTeX instalado).

Confere chaves, ambientes, cifrões, rótulos, citações, figuras e caracteres fora do ASCII, e conta as
palavras de texto corrido.   python conferir.py
"""
import re, sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
AQUI = Path(__file__).resolve().parent
ARQS = ["starmind.tex", "sec1_intro.tex", "sec2_methods.tex", "sec3_validation.tex", "sec4_results.tex",
        "sec5_discussion.tex", "sec6_conclusions.tex", "app_assumptions.tex", "app_tables.tex"]

tudo, palavras, erros = "", 0, 0
for a in ARQS:
    s = (AQUI / a).read_text(encoding="utf-8")
    tudo += s + "\n"
    sem = re.sub(r"(?<!\\)%.*", "", s)
    ab = sem.count("{") - sem.count(r"\{")
    fe = sem.count("}") - sem.count(r"\}")
    amb = {}
    for m in re.finditer(r"\\(begin|end)\{(\w+\*?)\}", sem):
        amb[m.group(2)] = amb.get(m.group(2), 0) + (1 if m.group(1) == "begin" else -1)
    abertos = [k for k, v in amb.items() if v]
    cifroes = len(re.findall(r"(?<!\\)\$", sem))
    fora = sorted(set(c for c in s if ord(c) > 127))
    corpo = re.sub(r"\\begin\{(table\*?|figure\*?|equation)\}.*?\\end\{\1\}", " ", sem, flags=re.S)
    corpo = re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?", " ", corpo)
    n = len(re.findall(r"[A-Za-z0-9][A-Za-z0-9,.'-]*", corpo))
    palavras += n
    ok = ab == fe and not abertos and cifroes % 2 == 0
    erros += not ok
    print(f"{a:22s} chaves {ab}/{fe} | ambientes {abertos or 'ok'} | cifrões {'ok' if cifroes % 2 == 0 else 'ÍMPAR'} | fora do ASCII {fora or '-'} | ~{n} palavras")
    # linhas de tabela com número de colunas diferente do cabeçalho
    for m in re.finditer(r"\\begin\{tabular\}\{(.*?)\}\n(.*?)\\end\{tabular\}", sem, flags=re.S):
        spec = re.sub(r"p\{[^}]*\}", "p", m.group(1))
        ncol = len(re.findall(r"[lcrp]", spec))
        for linha in m.group(2).split("\\\\"):
            l = linha.replace("\\hline", "").strip()
            if not l or l.startswith("\\multicolumn{" + str(ncol)):
                continue
            c = l.count("&") - l.count("\\&") + 1
            for mc in re.finditer(r"\\multicolumn\{(\d+)\}", l):
                c += int(mc.group(1)) - 1
            if c != ncol:
                erros += 1
                print(f"   TABELA: {c} colunas em vez de {ncol}: {l[:70]}")

rotulos = set(re.findall(r"\\label\{([^}]+)\}", tudo))
refs = set(re.findall(r"\\ref\{([^}]+)\}", tudo))
bib = set(re.findall(r"@\w+\{(\w+),", (AQUI / "refs.bib").read_text(encoding="utf-8")))
cit = set(k.strip() for m in re.findall(r"\\cite[a-z]*\*?(?:\[[^\]]*\])*\{([^}]+)\}", tudo) for k in m.split(","))
figs = re.findall(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}", tudo)
faltam = [f for f in figs if not (AQUI / "figuras" / f).exists()]
print("referências sem rótulo:", sorted(refs - rotulos) or "nenhuma")
print("rótulos sem referência:", sorted(rotulos - refs) or "nenhum")
print("citações sem entrada no .bib:", sorted(cit - bib) or "nenhuma")
print("entradas do .bib não citadas:", sorted(bib - cit) or "nenhuma")
print("figuras ausentes:", faltam or "nenhuma", f"({len(figs)} incluídas)")
print("tabelas:", len(re.findall(r"\\begin\{table\*?\}", tudo)), "| figuras:", len(re.findall(r"\\begin\{figure\*?\}", tudo)), "| texto corrido: ~", palavras, "palavras")
erros += bool(refs - rotulos) + bool(cit - bib) + bool(faltam)
print("RESULTADO:", "sem erros" if not erros else f"{erros} problema(s)")
