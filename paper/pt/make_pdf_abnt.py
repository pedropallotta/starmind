"""Builds the PDF of the Portuguese version in the ABNT format.

The text is edited in Claude Docs. Its PDF export does not follow ABNT (font, margins, page numbering) and
prints the formulas as LaTeX code. This script starts from the HTML export (starmind-paper-pt.html),
applies the format and prints the PDF with Microsoft Edge, with no dependencies beyond Python.

Usage:  python make_pdf_abnt.py            (writes starmind-paper-pt.pdf)
        python make_pdf_abnt.py --html     (writes only _abnt.html, for inspection in the browser)

Inputs, all in this folder:
  starmind-paper-pt.html      HTML export of the document (Claude Docs, "html" format)
  figures/image-<id>.jpg      document images, by the identifier that appears in <img src="blob/<id>">
  figures/chart-<id>.png     screenshot of the charts and diagrams, by the identifier in <figure data-embed="node/<id>">

Rules applied (ABNT NBR 6022:2018 and NBR 6024:2012, per the style guides of UFC and UFU, and the IBGE
tabular presentation standards, 1993):
  A4 paper; Times New Roman, size 12, single spacing throughout the paper; size 10 for page numbers, the
    footnote, and the titles, sources and notes of illustrations and tables;
  left and top margins of 3 cm, right and bottom of 2 cm; paragraph indent of 2 cm;
  pages numbered from the first, in Arabic numerals, in the top right corner, 2 cm from the edges;
  title in capitals, bold and centred, with the subtitle in lowercase after the colon; author
    right-aligned, with résumé, affiliation and e-mail in a footnote referenced by an asterisk;
  abstract without paragraph indent; unnumbered headings (abstract, references, appendix,
    acknowledgements) centred, in capitals and bold;
  numbered sections left-aligned, with graded emphasis (capitals and bold; bold; italic),
    separated from the text by a blank line; list items with the paragraph indent and the following lines under
    the first letter of the text;
  equations set off from the text, numbered in parentheses on the right;
  illustrations and tables with the title above and the source and notes below; tables with no vertical rules
    and no rules between body rows; boxed charts ("quadros") fully ruled;
  references single-spaced, left-aligned and separated by a blank line.
"""
import html
import pathlib
import re
import subprocess
import sys
import tempfile
import time

AQUI = pathlib.Path(__file__).resolve().parent
ENTRADA = AQUI / "starmind-paper-pt.html"
SAIDA_HTML = AQUI / "_abnt.html"
SAIDA_PDF = AQUI / "starmind-paper-pt.pdf"
EDGE = [r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"]
RECUO = "2cm"

# ---------------------------------------------------------------------------------------------------------
# Formulas: from the document's LaTeX to MathML, which Edge renders without libraries. Only the subset used in
# the paper is accepted; an unknown command stops the script, so that no formula comes out silently wrong.

GREGAS = {"Omega": "Ω", "rho": "ρ", "pi": "π", "alpha": "α", "Phi": "Φ", "theta": "θ", "lambda": "λ", "tau": "τ"}
SIMBOLOS = {"oplus": "⊕", "odot": "⊙"}
FUNCOES = {"cos", "sin", "log", "max", "min", "exp"}
DECIMAL = "\x01"   # the decimal comma, written {,} in LaTeX


class Fila:
    def __init__(self, itens):
        self.t, self.i = itens, 0

    def ver(self):
        return self.t[self.i] if self.i < len(self.t) else None

    def pegar(self):
        self.i += 1
        return self.t[self.i - 1]


def mrow(nos):
    return nos[0] if len(nos) == 1 else "<mrow>" + "".join(nos) + "</mrow>"


def grupo(f):
    """One argument: {...} or an atom."""
    if f.ver() != "{":
        no = atomo(f, ())
        return mrow(no) if isinstance(no, list) else no
    f.pegar()
    inicio = f.i
    nos = sequencia(f, "}")
    bruto = "".join(f.t[inicio:f.i])
    f.pegar()
    if re.fullmatch(r"[A-Za-z]{2,}", bruto):      # subscript that is a word (painel, lim): upright
        return f'<mi mathvariant="normal">{bruto}</mi>'
    return mrow(nos)


def sequencia(f, fim):
    nos = []
    while f.ver() is not None and f.ver() != fim:
        t = f.ver()
        if t in "^_":
            f.pegar()
            arg = grupo(f)
            base = nos.pop() if nos else "<mrow></mrow>"
            outro = "^" if t == "_" else "_"
            if f.ver() == outro:
                f.pegar()
                arg2 = grupo(f)
                sub, sup = (arg, arg2) if t == "_" else (arg2, arg)
                nos.append(f"<msubsup>{base}{sub}{sup}</msubsup>")
            else:
                marca = "msub" if t == "_" else "msup"
                nos.append(f"<{marca}>{base}{arg}</{marca}>")
            continue
        no = atomo(f, nos)
        if isinstance(no, list):      # function with the thin spaces around it
            nos.extend(no)
        elif no:
            nos.append(no)
    if f.ver() is None and fim is not None:
        raise ValueError(f"fórmula sem fechamento: falta {fim}")
    return nos


def atomo(f, antes):
    t = f.pegar()
    if t == "{":
        f.i -= 1
        return grupo(f)
    if t == r"\frac":
        return f"<mfrac>{grupo(f)}{grupo(f)}</mfrac>"
    if t == r"\dot":
        return f'<mover accent="true">{grupo(f)}<mo>˙</mo></mover>'
    if t == r"\left":
        abre = f.pegar()
        nos = sequencia(f, r"\right")
        f.pegar()
        fecha = f.pegar()
        return (f'<mrow><mo fence="true" stretchy="true">{abre}</mo>{"".join(nos)}'
                f'<mo fence="true" stretchy="true">{fecha}</mo></mrow>')
    if t == r"\,":
        return '<mspace width="0.167em"/>'
    if t == r"\!":
        return ""
    if t.startswith("\\"):
        nome = t[1:]
        if nome in GREGAS:
            return f"<mi>{GREGAS[nome]}</mi>"
        if nome in SIMBOLOS:
            return f'<mi mathvariant="normal">{SIMBOLOS[nome]}</mi>'
        if nome in FUNCOES:
            cola = f.ver() in ("(", "_", "^", r"\!", r"\left")
            fino = '<mspace width="0.167em"/>'
            antes_dela = fino if antes and antes[-1].startswith(("<mn", "<mi", "<msub", "<msup", "<mfrac")) else ""
            return [x for x in (antes_dela, f"<mi>{nome}</mi>", "" if cola else fino) if x]
        raise ValueError(f"comando LaTeX não previsto: {t}")
    if t[0].isdigit():
        return f"<mn>{t.replace(DECIMAL, ',')}</mn>"
    if t.isalpha():
        return f"<mi>{t}</mi>"
    if t == "-":
        prefixo = not antes or (antes[-1].startswith("<mo") and ")</mo>" not in antes[-1])
        return '<mo form="prefix">−</mo>' if prefixo else "<mo>−</mo>"
    if t in "=+/":
        return f"<mo>{t}</mo>"
    if t == ",":
        return '<mo separator="true">,</mo>'
    if t in "()":
        return f'<mo fence="true" stretchy="false">{t}</mo>'
    raise ValueError(f"símbolo não previsto na fórmula: {t!r}")


def formula(tex):
    """A display formula, with the number in parentheses on the right."""
    tex = html.unescape(tex).strip()
    numero = ""
    m = re.search(r"\\qquad\s*\((\d+)\)\s*$", tex)
    if m:
        numero, tex = m.group(1), tex[:m.start()]
    tex = tex.replace("{,}", DECIMAL)
    itens = re.findall(r"\\[A-Za-z]+|\\[,!]|[0-9]+(?:" + DECIMAL + r"[0-9]+)?|[A-Za-z]|\S", tex)
    nos = sequencia(Fila(itens), None)
    rotulo = f"({numero})" if numero else ""
    return (f'<div class="equacao"><span class="eq-lado"></span><math display="block">{"".join(nos)}</math>'
            f'<span class="eq-lado eq-num">{rotulo}</span></div>')


# ---------------------------------------------------------------------------------------------------------
# Running text: symbols with a subscript or superscript, which the document writes with _ and ^ (T_s, m_lim, λ^−1,3).

def simbolos(trecho):
    def fora_das_marcas(t):
        t = re.sub(r"(?<![\w/])([A-Za-zΦ])_([A-Za-z]+)\b", r"<i>\1</i><sub>\2</sub>", t)
        t = re.sub(r"\^([−-]?\d+(?:,\d+)?)", r"<sup>\1</sup>", t)
        t = re.sub(r"(?<=\S) = (?=\S)", " = ", t)     # no line break next to the equals sign
        return t
    partes = re.split(r"(<[^>]+>)", trecho)
    return "".join(p if p.startswith("<") else fora_das_marcas(p) for p in partes)


def so_texto(bloco):
    return html.unescape(re.sub(r"<[^>]+>", "", bloco)).strip()


# ---------------------------------------------------------------------------------------------------------
# Assembly

SEM_NUMERO = ("Resumo", "Abstract", "Referências", "Apêndice", "Agradecimentos", "Glossário", "Anexo")


def titulo(texto_html, classe):
    """TITLE in capitals: subtitle in lowercase (typographic distinction of the subtitle)."""
    t = re.sub(r"</?em>", "", texto_html)
    antes, sep, depois = t.partition(":")
    return f'<p class="{classe}">{antes.upper()}{sep}{depois}</p>'


def celulas(tabela):
    """Centres the numeric cells; the first column and the text cells stay left-aligned."""
    def marca(m):
        conteudo = m.group(1)
        txt = so_texto(conteudo)
        letras = sum(c.isalpha() for c in txt)
        numerica = any(c.isdigit() for c in txt) and len(txt) <= 24 and letras <= 5
        vazia = txt in ("", "–", "-", "…", "...")
        return f'<td class="n">{conteudo}</td>' if numerica or vazia else f"<td>{conteudo}</td>"
    return re.sub(r"<td>(.*?)</td>", marca, tabela, flags=re.S)


def montar(fonte):
    blocos = [m.group(0) for m in re.finditer(r"<(h[1-4]|p|pre|figure)\b.*?</\1>|<table>.*?</table>", fonte, re.S)]
    resto = fonte
    for b in blocos:
        resto = resto.replace(b, "", 1)
    if resto.strip():
        raise ValueError("trecho do HTML fora dos blocos previstos: " + resto.strip()[:200])

    saida, nota_autor, secao = [], "", ""
    avisos, n_eq, n_fig, n_tab = [], 0, 0, 0
    i = 0

    def imagem(bloco):
        m = re.search(r'<img src="blob/([^"]+)" alt="([^"]*)"', bloco)
        if m:
            arq = f"figures/image-{m.group(1)}.jpg"
            alt = m.group(2)
        else:
            m = re.search(r'data-embed="node/([^"]+)"', bloco)
            arq, alt = f"figures/chart-{m.group(1)}.png", ""
        if not (AQUI / arq).exists():
            raise FileNotFoundError(f"falta {arq}: baixe a imagem ou capture o gráfico do documento")
        classe = "fig grafico" if "grafico-" in arq else "fig"
        return f'<img class="{classe}" src="{arq}" alt="{alt}">'

    def eh_imagem(bloco):
        return bloco.startswith("<figure") or bloco.startswith("<p><img")

    while i < len(blocos):
        b = blocos[i]
        txt = so_texto(b)
        interno = re.sub(r"^<(\w+)[^>]*>|</\w+>$", "", b)

        if b.startswith("<h1"):
            saida.append(titulo(interno, "titulo"))
            if blocos[i + 1].startswith("<p><em>"):
                i += 1
                saida.append(titulo(re.sub(r"^<p>|</p>$", "", blocos[i]), "titulo titulo-outro"))
        elif b.startswith("<p><strong>") and txt.endswith("*") and not secao:
            saida.append(f'<p class="autor">{txt[:-1]}<sup>*</sup></p>')
            if not blocos[i + 1].startswith("<h2") and len(so_texto(blocos[i + 1])) < 60:
                i += 1
                saida.append(f'<p class="autor">{so_texto(blocos[i])}</p>')
        elif txt.startswith("* ") and not nota_autor:
            nota_autor = txt
        elif b.startswith("<h2"):
            secao = txt
            if txt.startswith(SEM_NUMERO):
                saida.append(f'<h2 class="sem-numero">{interno}</h2>')
            else:
                num, _, nome = interno.partition(" ")
                saida.append(f'<h2><span class="num">{num}</span><span>{nome}</span></h2>')
        elif b.startswith(("<h3", "<h4")):
            marca = b[1:3]
            num, _, nome = interno.partition(" ")
            saida.append(f'<{marca}><span class="num">{num}</span><span>{nome}</span></{marca}>')
        elif b.startswith("<pre"):
            tex = re.search(r"<code[^>]*>(.*?)</code>", b, re.S).group(1)
            saida.append(formula(tex))
            n_eq += 1
        elif re.match(r"(Figura|Tabela|Quadro) \d+ –", txt) and b.startswith("<p><strong>"):
            tipo = txt.split()[0]
            legenda = f'<p class="legenda">{simbolos(interno)}</p>'
            j = i + 1
            if tipo == "Figura":
                n_fig += 1
                grupos, atual = [], [legenda]
                while j < len(blocos):
                    c = blocos[j]
                    ct = so_texto(c)
                    if eh_imagem(c):
                        if any("<img" in x for x in atual):
                            grupos.append(atual)
                            atual = []
                        atual.append(imagem(c))
                    elif re.match(r"\([a-z]\) ", ct):
                        atual.append(f'<p class="sublegenda">{simbolos(re.sub(r"^<p>|</p>$", "", c))}</p>')
                    elif ct.startswith(("Fonte:", "Nota:", "Notas:")):
                        atual.append(f'<p class="fonte">{simbolos(re.sub(r"^<p>|</p>$", "", c))}</p>')
                    else:
                        break
                    j += 1
                grupos.append(atual)
                if not any("<img" in x for g in grupos for x in g):
                    avisos.append(f"sem imagem: {txt[:40]}")
                saida.append('<div class="ilustracao">' + "".join(f'<div class="junto">{"".join(g)}</div>' for g in grupos) + "</div>")
            else:
                n_tab += 1
                if not blocos[j].startswith("<table"):
                    raise ValueError(f"sem tabela depois de: {txt[:40]}")
                tabela = celulas(simbolos(blocos[j]))
                linhas = tabela.count("<tr")
                j += 1
                pes = []
                while j < len(blocos) and so_texto(blocos[j]).startswith(("Fonte:", "Nota:", "Notas:")):
                    pes.append(f'<p class="fonte">{simbolos(re.sub(r"^<p>|</p>$", "", blocos[j]))}</p>')
                    j += 1
                # a short table is not split across pages; a long one is, with the header repeated
                curta = linhas <= 26 and len(so_texto(tabela)) <= 2000
                classes = "tabela" + (" quadro" if tipo == "Quadro" else "") + (" junto" if curta else "")
                saida.append(f'<div class="{classes}">{legenda}{tabela}{"".join(pes)}</div>')
            i = j
            continue
        elif b.startswith("<p"):
            corpo = simbolos(interno)
            if secao.startswith("Referências"):
                classe = "ref"
            elif re.match(r"[a-z]\) ", txt):
                classe = "alinea"
            elif secao in ("Resumo", "Abstract") or txt.startswith("Versão provisória"):
                classe = "sem-recuo" + (" depois-de-linha" if not saida[-1].startswith("<h2") else "")
            elif txt[:1].islower():
                classe = "sem-recuo"      # continuation of the sentence after an equation ("em que ...")
            else:
                classe = ""
            if eh_imagem(b):
                raise ValueError("imagem fora de uma figura com título: " + b[:80])
            saida.append(f'<p class="{classe}">{corpo}</p>' if classe else f"<p>{corpo}</p>")
        else:
            raise ValueError("bloco não previsto: " + b[:80])
        i += 1

    corpo = "\n".join(saida)
    visivel = re.sub(r"<math.*?</math>", "", corpo, flags=re.S)
    for sobra in sorted(set(re.findall(r"\w+_\w+|\\[a-zA-Z]+|\w\^[\d−-]", re.sub(r"<[^>]+>", "", visivel)))):
        avisos.append(f"símbolo que pode ter ficado sem formato: {sobra}")
    print(f"{len(blocos)} blocos; {n_eq} equações; {n_fig} figuras; {n_tab} tabelas e quadros")
    for a in avisos:
        print("AVISO:", a)
    return corpo, nota_autor


def css(nota_autor):
    nota = nota_autor.replace("\\", "\\\\").replace('"', '\\"')
    return """
@page { size: A4; margin: 3cm 2cm 2cm 3cm;
  @top-right { content: counter(page); font: 10pt "Times New Roman", Times, serif; vertical-align: top; padding-top: 2cm; } }
@page :first { margin-bottom: 4.1cm;
  @bottom-left { content: "NOTA"; font: 10pt/1.15 "Times New Roman", Times, serif; text-align: justify; vertical-align: top;
    width: 16cm; padding-top: 4pt; margin-top: 0.35cm; background: linear-gradient(#000, #000) no-repeat left top / 5cm 0.5pt; }
  @bottom-center { content: none; } @bottom-right { content: none; } }
* { box-sizing: border-box; }
html { font: 12pt/1.15 "Times New Roman", Times, serif; color: #000; }
body { margin: 0; text-align: justify; hyphens: auto; overflow-wrap: break-word; }
p { margin: 0; text-indent: RECUO; orphans: 2; widows: 2; }
p.sem-recuo, p.ref, p.autor, p.titulo, p.legenda, p.sublegenda, p.fonte { text-indent: 0; }
p.depois-de-linha { margin-top: 1.15em; }
p.titulo { font-weight: bold; text-align: center; hyphens: none; }
p.titulo-outro { margin-top: 1.15em; }
p.autor { text-align: right; }
p.titulo + p.autor { margin-top: 1.15em; }
p.alinea { text-indent: -1.4em; padding-left: calc(RECUO + 1.4em); }
p.ref { text-align: left; hyphens: none; margin-bottom: 1.15em; overflow-wrap: anywhere; }
h2, h3, h4 { font-size: 12pt; margin: 1.15em 0; text-align: left; hyphens: none; break-after: avoid; display: flex; gap: 0.45em; }
h2 { font-weight: bold; text-transform: uppercase; }
h3 { font-weight: bold; }
h4 { font-weight: normal; font-style: italic; }
h2.sem-numero { display: block; text-align: center; }
h2 + h3, h3 + h4 { margin-top: 0; }
sup, sub { font-size: 0.7em; line-height: 0; }
.equacao { display: flex; align-items: center; margin: 1.15em 0; break-inside: avoid; }
.equacao math { flex: 1; font-family: "Cambria Math", "STIX Two Math", math; font-size: 12pt; }
.eq-lado { width: 3em; flex: none; }
.eq-num { text-align: right; }
.ilustracao, .tabela { margin: 1.15em 0; font-size: 10pt; }
.junto { break-inside: avoid; }
.ilustracao .junto + .junto { margin-top: 0.6em; }
p.legenda { text-align: center; margin-bottom: 0.35em; break-after: avoid; hyphens: none; }
.tabela p.legenda { text-align: justify; }
p.sublegenda { text-align: center; margin-top: 0.25em; }
p.fonte { margin-top: 0.3em; break-before: avoid; }
img.fig { display: block; max-width: 100%; max-height: 10cm; margin: 0 auto; }
img.grafico { width: 100%; max-height: none; }
table { width: 100%; border-collapse: collapse; font-size: 10pt; line-height: 1.15; text-align: left; hyphens: none;
  border-top: 1.2pt solid #000; border-bottom: 1.2pt solid #000; }
thead { display: table-header-group; }
th { font-weight: bold; text-align: center; vertical-align: middle; border-bottom: 0.6pt solid #000; padding: 3pt 4pt; }
td { vertical-align: top; padding: 2pt 4pt; }
td.n { text-align: center; }
th:first-child, td:first-child { text-align: left; }
tr { break-inside: avoid; }
.quadro table, .quadro th, .quadro td { border: 0.6pt solid #000; }
""".replace("RECUO", RECUO).replace("NOTA", nota)


def main():
    fonte = ENTRADA.read_text(encoding="utf-8")
    corpo, nota = montar(fonte)
    tit = so_texto(re.search(r"<h1.*?</h1>", fonte, re.S).group(0))
    pagina = (f'<!doctype html>\n<html lang="pt-BR">\n<head>\n<meta charset="utf-8">\n<title>{html.escape(tit)}</title>\n'
              f"<style>{css(nota)}</style>\n</head>\n<body>\n{corpo}\n</body>\n</html>\n")
    SAIDA_HTML.write_text(pagina, encoding="utf-8", newline="\n")
    if "--html" in sys.argv:
        print("gravado", SAIDA_HTML)
        return
    edge = next((e for e in EDGE if pathlib.Path(e).exists()), None)
    if not edge:
        sys.exit("Microsoft Edge não encontrado; abra _abnt.html num navegador Chromium e imprima em PDF, sem cabeçalho e rodapé")
    SAIDA_PDF.unlink(missing_ok=True)
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as perfil:
        subprocess.run([edge, "--headless", "--disable-gpu", "--no-pdf-header-footer", f"--user-data-dir={perfil}",
                        f"--print-to-pdf={SAIDA_PDF}", SAIDA_HTML.as_uri()], check=True, capture_output=True, timeout=300)
        # msedge.exe can return before the print finishes: wait for the PDF to appear and stop growing
        tamanho, fim = -1, time.time() + 300
        while time.time() < fim:
            time.sleep(1)
            if SAIDA_PDF.exists() and SAIDA_PDF.stat().st_size == tamanho > 0:
                break
            tamanho = SAIDA_PDF.stat().st_size if SAIDA_PDF.exists() else -1
        else:
            sys.exit("Edge did not write the PDF within 5 minutes")
    SAIDA_HTML.unlink()
    print("gravado", SAIDA_PDF, f"({SAIDA_PDF.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
