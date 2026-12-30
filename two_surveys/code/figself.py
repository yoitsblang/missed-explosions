"""The picture for the self test: where the 198 ratios fall."""
import os, csv, io, itertools
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from swap import LINES, TOL

HERE = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(io.open(os.path.join(HERE, "self_disagree.csv"),
                                   encoding="utf-8")))
r = np.array([float(x["ratio"]) for x in rows])

pl = []
for (n1, l1), (n2, l2) in itertools.combinations(LINES.items(), 2):
    q = (l1 / l2) if l1 > l2 else (l2 / l1)
    nm = ("%s / %s" % (n1, n2)) if l1 > l2 else ("%s / %s" % (n2, n1))
    if 1.0 < q <= 6.0:
        pl.append((q, nm))

BG = "#0b0e13"
fig, ax = plt.subplots(figsize=(10.4, 5.9), facecolor=BG)
ax.set_facecolor(BG)
bins = np.arange(1.0, 3.0, 0.01)
ax.hist(r[r < 3.0], bins=bins, color="#4f9ad8", edgecolor="none")
for q, nm in pl:
    if q < 3.0:
        ax.axvline(q, color="#e08a3c", lw=0.9, alpha=0.5, zorder=0)
lab = [(1.2746, "C IV read as\nLyman alpha", 22, 1.38, 29),
       (2.2723, "oxygen two read as\nhelium two", 9, 1.72, 21),
       (2.3446, "H-alpha read as\nmagnesium two", 17, 2.47, 29)]
for q, nm, n, tx, ty in lab:
    ax.annotate(nm + "\n%d objects" % n, xy=(q, n + 0.6), xytext=(tx, ty),
                color="#f2f5f9", fontsize=9.5, ha="left", va="top",
                arrowprops=dict(arrowstyle="-", color="#e08a3c", lw=1.1))
ax.set_xlim(1.0, 3.0)
ax.set_ylim(0, 38)
n0 = int(((r >= 1.0) & (r < 1.02)).sum())
ax.annotate("%d differ by only 1 to 2 per cent:\nordinary measuring noise,\nnot a swap (bar cut off)" % n0,
            xy=(1.013, min(n0, 36)), xytext=(1.06, 36),
            color="#9fb0c2", fontsize=9.5, ha="left", va="top",
            arrowprops=dict(arrowstyle="-", color="#4f9ad8", lw=1.0))
ax.set_xlabel("one answer divided by the other, as (1 + z)", color="#c6d0dc")
ax.set_ylabel("objects", color="#c6d0dc")
ax.set_title("DESI measured these 198 quasars twice and got two different "
             "answers.\nThe orange lines are where a swapped line name "
             "would put them.", color="#f2f5f9", fontsize=13, pad=13,
             linespacing=1.4)
ax.tick_params(colors="#8795a6")
for s in ax.spines.values():
    s.set_color("#2a3340")
fig.text(0.5, 0.015, "60,316 repeat observations, both marked clean by "
         "DESI's own flag. 500 made-up ratio lists catch a median of 1; "
         "the real list catches 66.", ha="center", color="#8795a6",
         fontsize=9)
fig.subplots_adjust(left=0.075, right=0.97, top=0.845, bottom=0.145)
out = os.path.join(HERE, "fig", "self_test.png")
fig.savefig(out, dpi=165, facecolor=BG)
print(out)
