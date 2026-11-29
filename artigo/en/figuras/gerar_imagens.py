"""Imagens do céu da versão em inglês do artigo, geradas pela própria simulação (Edge sem interface).

Usa a base dos roteiros de análise (Starmind/analise/comum.py) e o roteiro imagens_en.js desta pasta.
Requisitos: os de analise/comum.py e o pacote Pillow.   python gerar_imagens.py
"""
import base64, json, sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[2] / "analise"))
import comum, variantes  # noqa: E402

from PIL import Image, ImageDraw, ImageFont  # noqa: E402

ROTEIRO = str(AQUI / "imagens_en.js")


def rodar(figs, html=None):
    r = comum.rodar(ROTEIRO, html=html, prefixo="window.__FIGS = " + json.dumps(figs, ensure_ascii=False) + ";\n")
    for k in [k for k in r if k.startswith("__img:")]:
        (AQUI / k[6:]).write_bytes(base64.b64decode(r.pop(k).split(",", 1)[1]))
        print("gravado:", k[6:])
    print(json.dumps(r["info"], ensure_ascii=False))
    return r["info"]


def painel(nome, letra, horizonte_y, k):
    """Corta a faixa preta do relevo abaixo da escala de azimute e escreve a letra do painel."""
    im = Image.open(AQUI / nome).convert("RGB")
    im = im.crop((0, 0, im.width, min(im.height, int(horizonte_y + 72 * k))))
    try:
        fonte = ImageFont.truetype("arialbd.ttf", int(30 * k))
    except Exception:
        fonte = ImageFont.load_default()
    d = ImageDraw.Draw(im)
    d.text((28, 18), letra, fill=(255, 255, 255), font=fonte, stroke_width=4, stroke_fill=(0, 0, 0))
    im.save(AQUI / nome, quality=90)
    print("gravado:", nome, im.size)


def lado_a_lado(a, b, saida, corte=None):
    """Junta duas imagens com as letras (a) e (b); corte = (x0, y0, x1, y1) aplicado às duas."""
    A, B = Image.open(AQUI / a).convert("RGB"), Image.open(AQUI / b).convert("RGB")
    if corte:
        A, B = A.crop(corte), B.crop(corte)
    W = Image.new("RGB", (A.width * 2 + 16, A.height), (0, 0, 0))
    W.paste(A, (0, 0)); W.paste(B, (A.width + 16, 0))
    try:
        fonte = ImageFont.truetype("arialbd.ttf", 40)
    except Exception:
        fonte = ImageFont.load_default()
    d = ImageDraw.Draw(W)
    d.text((20, 14), "(a)", fill=(255, 255, 255), font=fonte); d.text((A.width + 36, 14), "(b)", fill=(255, 255, 255), font=fonte)
    W.save(AQUI / saida, quality=90)
    for f in (a, b):
        (AQUI / f).unlink()
    print("gravado:", saida, W.size)


if __name__ == "__main__":
    # Cenas de referência: quatro marcos e céu inteiro, com a escala de azimute
    # As quatro cenas são impressas com 88 mm de largura: a escala de azimute é ampliada K vezes para ficar legível,
    # e o rumo da câmera (azimute 70°, elevação 26°, campo de 80°) vai para a legenda da figura.
    K = 2.2
    info = rodar([["fig_sky_2026", "2026", 0.5, True, K], ["fig_sky_2035", "2035", 0.5, True, K], ["fig_sky_2038", "2038", 0.5, True, K],
                  ["fig_sky_2040", "2040", 0.5, True, K], ["fig_allsky", "2040, céu inteiro", 0.5, True], ["_pa", "2040, céu inteiro", 0.5, False]])
    for nome, letra in (("fig_sky_2026", "(a)"), ("fig_sky_2035", "(b)"), ("fig_sky_2038", "(c)"), ("fig_sky_2040", "(d)")):
        painel(nome + ".jpg", letra, info[nome]["horizonte_y"], K)
    # Painel 20° fora do Sol (hipótese de Jangid et al., 2026), mesma cena, sem a escala
    rodar([["_pb", "2040, céu inteiro", 0.5, False]], html=variantes.painel_fora20(comum.ler_html()))
    lado_a_lado("_pa.jpg", "_pb.jpg", "fig_pointing.jpg", corte=(420, 0, 1500, 1080))
