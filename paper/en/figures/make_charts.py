"""Charts of the English version of the paper (vector PDF, for LaTeX).

Reads the results in Starmind/analysis/results and writes the PDFs to this folder.
Requirement: Python 3 with matplotlib.   python make_charts.py [--png]
"""
import csv, json, sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

AQUI = Path(__file__).resolve().parent
RES = AQUI.parents[2] / "analysis" / "results"
PNG = "--png" in sys.argv

# Categorical palette in fixed order (validated for colour blindness); the line style repeats the identity in black and white.
C1, C2, C3, C4 = "#257de0", "#f47230", "#00b894", "#f2a600"
TINTA, MUDO, GRADE = "#1a1a1a", "#6b6b6b", "#e7e7e7"
COL1, COL2 = 3.35, 7.0   # one- and two-column widths, in inches

plt.rcParams.update({
    "font.family": "STIXGeneral", "mathtext.fontset": "stix", "font.size": 8.5,
    "axes.edgecolor": "#8a8a8a", "axes.linewidth": 0.6, "axes.labelcolor": TINTA,
    "xtick.color": MUDO, "ytick.color": MUDO, "xtick.labelcolor": TINTA, "ytick.labelcolor": TINTA,
    "xtick.direction": "out", "ytick.direction": "out", "xtick.major.size": 2.5, "ytick.major.size": 2.5,
    "axes.grid": True, "grid.color": GRADE, "grid.linewidth": 0.5, "axes.axisbelow": True,
    "axes.spines.top": False, "axes.spines.right": False, "legend.frameon": False, "legend.fontsize": 8,
    "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})


def salvar(fig, nome):
    fig.savefig(AQUI / (nome + ".pdf"))
    if PNG:
        fig.savefig(AQUI / (nome + ".png"), dpi=200)
    plt.close(fig)
    print("gravado:", nome + ".pdf")


def ceu_no_zenite():
    """Zenith sky brightness: simulation and measurements (data of Figure 5 of the Portuguese version)."""
    sol = [-6, -9, -10, -12, -13, -14, -15, -16, -18]
    tip = [13.32, 17.06, 18.23, 19.94, 20.37, 20.91, 21.07, 21.19, 21.23]
    limpo = [13.41, 17.15, 18.28, 19.91, 20.32, 20.84, 20.99, 21.11, 21.15]
    par = [13.30, 17.00, 18.01, 19.67, 20.34, 20.89, 21.32, 21.41, 21.51]
    outras = {-6: (13.06, 14.15), -9: (17.06, 17.82), -12: (19.81, 20.30), -15: (21.00, 21.75)}
    noite = dict(tip=21.30, limpo=21.22, par=(21.5, 21.9), outras=(21.3, 22.1))
    xn = -20.6   # position of the "full night" column
    X = lambda s: -s   # axis: solar depression, increasing to the right
    fig, ax = plt.subplots(figsize=(COL1, 2.75))
    for s, (lo, hi) in outras.items():
        ax.plot([X(s) + 0.25] * 2, [lo, hi], color=MUDO, lw=1.0, marker="_", ms=4, zorder=2)
    ax.plot([X(xn) + 0.25] * 2, noite["outras"], color=MUDO, lw=1.0, marker="_", ms=4, zorder=2, label="Other sites (range)")
    ax.plot([X(xn) - 0.25] * 2, noite["par"], color=TINTA, lw=1.0, marker="_", ms=4, zorder=2)
    ax.plot([X(s) for s in sol], limpo, color=C2, lw=1.2, ls=(0, (4, 2)), marker="o", ms=2.6, zorder=3, label="Simulated, clean air")
    ax.plot([X(s) for s in sol], tip, color=C1, lw=1.5, marker="o", ms=3.2, zorder=4, label="Simulated, typical air")
    ax.plot([X(xn)], [noite["limpo"]], color=C2, marker="o", ms=2.6, ls="none", zorder=3)
    ax.plot([X(xn)], [noite["tip"]], color=C1, marker="o", ms=3.2, ls="none", zorder=4)
    ax.plot([X(s) for s in sol], par, ls="none", marker="s", ms=4.2, mfc="none", mec=TINTA, mew=0.8, zorder=5, label="Paranal (measured)")
    ax.axvline(19.3, color="#bdbdbd", lw=0.6, ls=(0, (2, 3)))
    ax.set_xlim(5, 21.6); ax.set_ylim(22.6, 12.6)
    ax.set_xticks([6, 9, 12, 15, 18, X(xn)]); ax.set_xticklabels(["$-6$", "$-9$", "$-12$", "$-15$", "$-18$", "night"])
    ax.set_xlabel("Solar altitude (deg)"); ax.set_ylabel(r"Zenith sky brightness, $V$ (mag arcsec$^{-2}$)")
    h, l = ax.get_legend_handles_labels()
    o = [l.index(k) for k in ("Simulated, typical air", "Simulated, clean air", "Paranal (measured)", "Other sites (range)")]
    ax.legend([h[i] for i in o], [l[i] for i in o], loc="upper right", handlelength=2.2, borderaxespad=0.2)
    salvar(fig, "fig_zenith_sky")


def noite_inteira():
    """Visible satellites through the night of 7 to 8 August 2040, in the three orbital-plane scenarios."""
    casos = json.loads((RES / "planes.json").read_text(encoding="utf-8"))["noite_de_2040"]
    assert len(casos) == 3, len(casos)
    nomes = ["Nodes ±10° (reference)", "Exact nodes", "All at 18:00 ± 45 min"]   # ° and ± as text: in mathtext the degree sign is set apart from the number
    est = [dict(color=C1, lw=1.5, zorder=4), dict(color=C2, lw=1.2, ls=(0, (4, 2)), zorder=3), dict(color=C3, lw=1.2, ls=(0, (1, 1.5)), zorder=2)]
    por_do_sol = 18 + 3 / 60
    fig, ax = plt.subplots(figsize=(COL1, 2.6))
    for caso, nome, e in zip(casos, nomes, est):
        h = [por_do_sol + p[0] / 60 for p in caso["serie"]]
        v = [p[2] / 1000 for p in caso["serie"]]
        ax.plot(h, v, label=nome, **e)
    ax.set_xlim(17, 31.5); ax.set_ylim(0, 30)
    tk = list(range(18, 32, 2)); ax.set_xticks(tk); ax.set_xticklabels([f"{t % 24:02d}:00" for t in tk])
    ax.set_xlabel("Local time (UTC$-$3), 7–8 August 2040"); ax.set_ylabel("Visible satellites (thousands)")
    ax.legend(loc="center", bbox_to_anchor=(0.52, 0.62), handlelength=2.0, fontsize=7.5)
    salvar(fig, "fig_night")


def latitudes_24h():
    """Count over 24 hours at four latitudes, in austral winter and summer."""
    linhas = list(csv.DictReader((RES / "grid_latitudes.csv").open(encoding="utf-8")))
    h = [12 + float(r["min"]) / 60 for r in linhas]
    lat = [("0", "0°", dict(color=C1, lw=1.3)), ("14", "14° S", dict(color=C2, lw=1.3, ls=(0, (4, 2)))),
           ("30", "30° S", dict(color=C3, lw=1.3, ls=(0, (1, 1.5)))), ("50", "50° S", dict(color=C4, lw=1.3, ls=(0, (5, 1.5, 1, 1.5))))]
    fig, eixos = plt.subplots(2, 1, figsize=(COL1, 4.3), sharex=True, sharey=True)
    for ax, mes, titulo in zip(eixos, ("jun", "jan"), ("(a) 10 June 2040, austral winter", "(b) 3 January 2041, austral summer")):
        for chave, nome, e in lat:
            ax.plot(h, [float(r[mes + chave]) / 1000 for r in linhas], label=nome, **e)
        ax.set_title(titulo, loc="left", fontsize=8.5, pad=3)
        ax.set_ylabel("Visible satellites (thousands)")
    eixos[0].set_ylim(0, 34); eixos[0].set_xlim(15, 33)
    tk = list(range(16, 34, 4)); eixos[1].set_xticks(tk); eixos[1].set_xticklabels([f"{t % 24:02d}:00" for t in tk])
    eixos[1].set_xlabel("Local mean solar time")
    eixos[0].legend(loc="center", bbox_to_anchor=(0.5, 0.6), ncol=1, handlelength=2.6)
    fig.subplots_adjust(hspace=0.22)
    salvar(fig, "fig_latitudes")


def maximo_por_latitude():
    """Peak number of simultaneously visible satellites, by latitude, at three times of the year."""
    lats = json.loads((RES / "coverage.json").read_text(encoding="utf-8"))["latitudes"]
    datas = [("2040-06-10", "10 June 2040", dict(color=C1, lw=1.4, marker="o", ms=3.2)),
             ("2040-10-06", "6 October 2040", dict(color=C2, lw=1.2, ls=(0, (4, 2)), marker="s", ms=3.0)),
             ("2041-01-03", "3 January 2041", dict(color=C3, lw=1.2, ls=(0, (1, 1.5)), marker="^", ms=3.4))]
    fig, ax = plt.subplots(figsize=(COL1, 2.6))
    for data, nome, e in datas:
        pts = sorted((r["latitude"], r["maximo"] / 1000) for r in lats if r["data"] == data)
        assert len(pts) == 13, (data, len(pts))
        ax.plot([p[0] for p in pts], [p[1] for p in pts], label=nome, **e)
    for x in (-66.56, 66.56):
        ax.axvline(x, color="#bdbdbd", lw=0.6, ls=(0, (2, 3)))
    ax.set_xlim(-90, 90); ax.set_ylim(0, 35)
    ax.set_xticks([-90, -60, -30, 0, 30, 60, 90]); ax.set_xticklabels(["90° S", "60° S", "30° S", "0°", "30° N", "60° N", "90° N"])
    ax.set_xlabel("Latitude"); ax.set_ylabel("Peak visible satellites (thousands)")
    # Legend outside the axes, above the plot: inside them it covered the October and January curves.
    ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.01), ncol=3, handlelength=2.0, columnspacing=1.0,
              handletextpad=0.5, borderaxespad=0.0, fontsize=7.5)
    salvar(fig, "fig_latmax")


if __name__ == "__main__":
    ceu_no_zenite(); noite_inteira(); latitudes_24h(); maximo_por_latitude()
