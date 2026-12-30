import os, itertools, math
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
BLUE, ORANGE, GREEN = "#4e8ff7", "#f08a3c", "#39c08a"

a = np.load(os.path.join(HERE, "pair_z.npy"))
zd, zs, dis = a[0], a[1], a[2] > 0.5

# ---- figure 1: the seam test ----
L = 1549.5
w = L * (1.0 + zs)
step = 100
xs, ys, es = [], [], []
for a0 in range(4200, 8000, step):
    m = (w >= a0) & (w < a0 + step)
    n = int(m.sum())
    if n < 150:
        continue
    d = int(dis[m].sum())
    xs.append(a0 + step / 2)
    ys.append(100.0 * d / n)
    es.append(100.0 * math.sqrt(max(d, 1)) / n)

fig, ax = plt.subplots(figsize=(10, 5.4))
ax.axvspan(5650, 6350, color=ORANGE, alpha=0.16, lw=0)
ax.axvspan(5660, 5930, color=BLUE, alpha=0.22, lw=0)
ax.axvspan(7420, 7720, color=BLUE, alpha=0.22, lw=0)
ax.text(6000, 7.3, "where SDSS glues its\ntwo cameras together",
        color=ORANGE, ha="center", fontsize=10)
ax.text(7570, 5.6, "DESI's second seam", color=BLUE, ha="center", fontsize=10)
ax.errorbar(xs, ys, yerr=es, fmt="o-", color=GREEN, ms=4, lw=2,
            ecolor="#2a7a5a", capsize=0)
ax.set_xlabel("where the carbon line of the quasar lands in the spectrum "
              "(angstrom)")
ax.set_ylabel("the two surveys disagree (%)")
ax.set_title("If a camera seam caused wrong distances, this line would jump "
             "inside the shaded bands.\nIt does not. It just rises.",
             fontsize=12, color="#e8e8ea", loc="left")
ax.set_ylim(0, 9)
ax.grid(alpha=0.12)
fig.tight_layout()
fig.savefig(os.path.join(OUT, "seam_test.png"), dpi=150)
plt.close(fig)

# ---- figure 2: the swap fingerprint ----
LINES = {"Lyb+OVI": 1033.8, "Lya": 1215.67, "SiIV": 1399.8, "CIV": 1549.5,
         "HeII": 1640.4, "CIII]": 1908.7, "MgII": 2799.1, "[OII]": 3727.4,
         "Hbeta": 4861.3, "[OIII]": 5006.8, "Halpha": 6562.8}
PRETTY = {"CIV": "C IV", "Lya": "Lyman alpha", "MgII": "Mg II",
          "Halpha": "H alpha", "[OIII]": "[O III]", "[OII]": "[O II]",
          "HeII": "He II", "CIII]": "C III]", "Hbeta": "H beta",
          "SiIV": "Si IV", "Lyb+OVI": "Lyman beta"}
TOL = 0.004
r = (1.0 + zd[dis]) / (1.0 + zs[dis])
r = np.where(r < 1.0, 1.0 / r, r)
r = r[r > 1.05]

cands = []
for (n1, l1), (n2, l2) in itertools.combinations(LINES.items(), 2):
    hi, lo = (l1, l2) if l1 > l2 else (l2, l1)
    ratio = hi / lo
    if not (1.05 < ratio < 2.6):
        continue
    n = int((np.abs(r / ratio - 1.0) < TOL).sum())
    if n >= 10:
        nm = "%s read as %s" % (PRETTY[n1 if l1 > l2 else n2],
                                PRETTY[n2 if l1 > l2 else n1])
        cands.append((ratio, nm, n))
cands.sort()

fig, ax = plt.subplots(figsize=(11, 5.8))
bins = np.linspace(1.05, 2.6, 320)
ax.hist(r, bins=bins, color=BLUE, alpha=0.95, lw=0)
top = 0
for ratio, nm, n in cands:
    top = max(top, n)
for ratio, nm, n in cands:
    ax.axvline(ratio, color=ORANGE, lw=1.0, alpha=0.55)
label = sorted(cands, key=lambda c: -c[2])[:4]
label.sort()
for i, (ratio, nm, n) in enumerate(label):
    y = top * (1.22 + 0.19 * (i % 2))
    ax.annotate("%s  (%d)" % (nm, n), xy=(ratio, n + top * 0.05),
                xytext=(ratio, y), color=ORANGE, ha="center", fontsize=10,
                arrowprops=dict(color=ORANGE, arrowstyle="-", lw=0.9))
ax.set_ylim(0, top * 1.7)
ax.set_xlabel("(1 + one survey's distance) divided by (1 + the other's)")
ax.set_ylabel("quasars")
ax.set_title("When the two surveys disagree, the ratio is usually the ratio "
             "of two spectral lines\nthat were mistaken for each other. "
             "Orange marks every such ratio that catches 10 or more.",
             fontsize=12, loc="left")
ax.grid(alpha=0.12)
fig.tight_layout()
fig.savefig(os.path.join(OUT, "swaps.png"), dpi=150)
plt.close(fig)
print("wrote", os.listdir(OUT))
