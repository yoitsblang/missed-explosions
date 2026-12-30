"""Both surveys in the same ratio space: DESI's 198 against SDSS's 1,048.

The point of the picture is that the two piles sit on the same vertical
lines, so the failure is not one survey's. Each survey is drawn as a
share of its own disagreements, because SDSS has five times as many.
"""
import os, csv, io, itertools
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from swap import LINES, TOL

HERE = os.path.dirname(os.path.abspath(__file__))

def load(f):
    rows = list(csv.DictReader(io.open(os.path.join(HERE, f), encoding="utf-8")))
    return np.array([float(x["ratio"]) for x in rows])

d = load("self_disagree.csv")
s = load("sdss_self_disagree.csv")

pl = []
for (n1, l1), (n2, l2) in itertools.combinations(LINES.items(), 2):
    q = (l1 / l2) if l1 > l2 else (l2 / l1)
    if 1.0 < q <= 6.0:
        pl.append(q)

BG = "#0b0e13"
FG = "#f2f5f9"
DESI = "#4f9ad8"
SDSS = "#e0a33c"
fig, axes = plt.subplots(2, 1, figsize=(10.4, 7.4), facecolor=BG, sharex=True,
                         gridspec_kw=dict(hspace=0.10))
bins = np.arange(1.0, 3.0, 0.01)
for ax, a, nm, col, tot in ((axes[0], d, "DESI DR1", DESI, len(d)),
                            (axes[1], s, "SDSS DR18", SDSS, len(s))):
    ax.set_facecolor(BG)
    for q in pl:
        if q < 3.0:
            ax.axvline(q, color="#6c7684", lw=0.9, alpha=0.45, zorder=0)
    w = np.ones(int((a < 3.0).sum())) * 100.0 / tot
    ax.hist(a[a < 3.0], bins=bins, weights=w, color=col, edgecolor="none",
            zorder=2)
    ax.set_ylabel("per cent of this survey's\ndisagreeing pairs",
                  color=FG, fontsize=10)
    ax.text(0.988, 0.93, "%s   %d disagreeing pairs" % (nm, tot),
            transform=ax.transAxes, color=col, fontsize=13, ha="right",
            va="top", fontweight="bold")
    ax.set_ylim(0, 16)
    n0 = 100.0 * float(((a >= 1.0) & (a < 1.02)).sum()) / tot
    if n0 > 16:
        ax.annotate("%.0f %% differ by only 1 to 2 per cent:\nordinary measuring "
                    "noise, not a swap\n(bar runs off the top)" % n0,
                    xy=(1.016, 15.0), xytext=(1.075, 15.4), color="#9aa5b4",
                    fontsize=9.5, ha="left", va="top",
                    arrowprops=dict(arrowstyle="-", color="#6c7684", lw=1.0))
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    for sp in ("bottom", "left"):
        ax.spines[sp].set_color("#39414e")
    ax.tick_params(colors="#9aa5b4", labelsize=9.5)

for q, nm, ty in ((1.2746, "C IV read as\nLyman alpha", 10.4),
                  (2.3025, "magnesium two read\nas Lyman alpha", 13.6)):
    axes[1].annotate(nm, xy=(q, 5.6), xytext=(q + 0.07, ty), color=FG,
                     fontsize=9.5, ha="left", va="top",
                     arrowprops=dict(arrowstyle="-", color=SDSS, lw=1.1))
axes[0].annotate("every grey line is a ratio two of the eleven\n"
                 "named lines would give if swapped",
                 xy=(2.76, 1.0), xytext=(2.30, 11.4), color="#9aa5b4",
                 fontsize=9.5, ha="left", va="top",
                 arrowprops=dict(arrowstyle="-", color="#6c7684", lw=1.0))
axes[1].set_xlim(1.0, 3.0)
axes[1].set_xlabel("ratio of the two published (1 + z) values for the same object",
                   color=FG, fontsize=11)
axes[0].set_title("Two surveys handed the same quasar twice: where the "
                  "disagreements land",
                  color=FG, fontsize=14.5, pad=12, loc="left")
fig.text(0.125, 0.025,
         "Each survey measured against itself only: same object, same "
         "telescope, same pipeline, both marked clean.\n"
         "DESI 198 of 60,316 repeat pairs differ by more than 1 per cent "
         "(0.328 %); SDSS 1,048 of 212,243 (0.494 %).",
         color="#9aa5b4", fontsize=9.5, va="bottom")
fig.subplots_adjust(left=0.125, right=0.985, top=0.915, bottom=0.145)
out = os.path.join(HERE, "fig", "both_self.png")
fig.savefig(out, dpi=150, facecolor=BG)
print("wrote", out)
