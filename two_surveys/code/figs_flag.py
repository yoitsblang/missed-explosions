"""The flag figure: what a quality cut removes, and what it leaves."""
import os, math
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "fig")
os.makedirs(OUT, exist_ok=True)
plt.rcParams.update({"figure.facecolor": "#0d0d10", "axes.facecolor": "#0d0d10",
                     "text.color": "#e8e8ea", "axes.labelcolor": "#e8e8ea",
                     "xtick.color": "#b8b8bc", "ytick.color": "#b8b8bc",
                     "axes.edgecolor": "#3a3a40", "font.size": 11})
BLUE, ORANGE, GREEN, GREY = "#4e8ff7", "#f08a3c", "#39c08a", "#6b6b73"

# numbers from flags.py / flags2.py, 30 Dec 2026
LABELS = ["more than 1%", "more than 10%", "more than 30%"]
CLEAN = [2790, 1343, 858]          # SDSS flag says fine
FLAG = [3932, 2997, 1670]          # SDSS flag says look again
RATE_CLEAN = [0.7900, 0.3803, 0.2430]
RATE_FLAG = [22.7889, 17.3699, 9.6789]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.6, 5.2))

# left: how often each half disagrees, on a log scale, one axis
x = np.arange(3)
ax1.set_yscale("log")
for i in range(3):
    ax1.plot([x[i] - 0.17, x[i] - 0.17], [0.05, RATE_CLEAN[i]], color=GREEN,
             lw=9, solid_capstyle="butt")
    ax1.plot([x[i] + 0.17, x[i] + 0.17], [0.05, RATE_FLAG[i]], color=ORANGE,
             lw=9, solid_capstyle="butt")
    ax1.text(x[i] - 0.17, RATE_CLEAN[i] * 1.25, "%.2f%%" % RATE_CLEAN[i],
             ha="center", color=GREEN, fontsize=10)
    ax1.text(x[i] + 0.17, RATE_FLAG[i] * 1.25, "%.1f%%" % RATE_FLAG[i],
             ha="center", color=ORANGE, fontsize=10)
    ax1.text(x[i], 0.062, u"\u00d7%.0f" % (RATE_FLAG[i] / RATE_CLEAN[i]),
             ha="center", color="#b8b8bc", fontsize=10)
ax1.set_xticks(x)
ax1.set_xticklabels(LABELS)
ax1.set_ylim(0.05, 400)
ax1.set_ylabel("share of pairs that disagree by this much")
ax1.set_title("The flag works: flagged spectra disagree 29 to 46 times more often",
              fontsize=12, pad=12)
ax1.text(0.03, 0.955, "SDSS flag says the redshift is fine", color=GREEN,
         transform=ax1.transAxes, fontsize=10, va="top")
ax1.text(0.03, 0.885, "SDSS flag says look again", color=ORANGE,
         transform=ax1.transAxes, fontsize=10, va="top")
ax1.grid(axis="y", color="#26262c", lw=0.8)
ax1.set_axisbelow(True)

# right: of every serious disagreement, what a flag cut still leaves
tot = [c + f for c, f in zip(CLEAN, FLAG)]
for i in range(3):
    left = 0.0
    ax2.barh(i, FLAG[i], color=ORANGE, height=0.42, edgecolor="#0d0d10", lw=2)
    ax2.barh(i, CLEAN[i], left=FLAG[i], color=GREEN, height=0.42,
             edgecolor="#0d0d10", lw=2)
    ax2.text(tot[i] + 90, i, "%d left, %.0f%% of %d"
             % (CLEAN[i], 100.0 * CLEAN[i] / tot[i], tot[i]),
             va="center", color="#e8e8ea", fontsize=10)
ax2.set_yticks(range(3))
ax2.set_yticklabels(LABELS)
ax2.set_ylim(2.55, -0.95)
ax2.set_xlim(0, max(tot) * 1.42)
ax2.set_xlabel("quasars whose two distances disagree")
ax2.set_title("What a quality cut leaves behind", fontsize=12, pad=12)
ax2.text(150, -0.72, "removed by the flag", color=ORANGE, fontsize=10, va="center")
ax2.text(3100, -0.72, "survives the flag", color=GREEN, fontsize=10, va="center")
ax2.grid(axis="x", color="#26262c", lw=0.8)
ax2.set_axisbelow(True)

fig.suptitle("370,406 quasars measured by DESI and SDSS, split by SDSS's own quality flag",
             fontsize=13, y=0.99)
fig.tight_layout(rect=(0, 0, 1, 0.95))
fig.savefig(os.path.join(OUT, "flag_test.png"), dpi=150)
print("wrote fig/flag_test.png")
