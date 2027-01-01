"""Table and picture for the galaxy result: which line confusions the clean disagreements sit on."""
import os; os.environ["OPENBLAS_NUM_THREADS"] = "1"
import numpy as np, itertools, csv, gal
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
p = np.load("gal_pairs.npy"); k = p[2] == 0
zd, zs, ra, de = p[0][k], p[1][k], p[9][k], p[10][k]
r = np.log((1 + np.maximum(zd, zs)) / (1 + np.minimum(zd, zs)))
dis = r > np.log(1.01)
print("clean pairs %d, disagreeing %d" % (k.sum(), dis.sum()))
L = gal.GAL
pairs = [(abs(np.log(L[x] / L[y])), x, y) for x, y in itertools.combinations(L, 2)]
T = np.log(1.004)
def members(target):
    m = dis & (np.abs(r - target) < T)
    return np.where(m)[0]
rows = []
for name, target in (("[OII]/Halpha", abs(np.log(L["[OII]"] / L["Halpha"]))),):
    for i in members(target):
        rows.append(dict(ra="%.6f" % ra[i], dec="%.6f" % de[i],
                         z_desi="%.5f" % zd[i], z_sdss="%.5f" % zs[i],
                         ratio="%.5f" % float(np.exp(r[i])), swap=name))
with open("gal_oii_halpha.csv", "w", newline="\n", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["ra", "dec", "z_desi", "z_sdss", "ratio", "swap"]); w.writeheader()
    for x in rows: w.writerow(x)
print("wrote gal_oii_halpha.csv", len(rows), "rows")
lo = [x for x in rows if float(x["z_desi"]) < float(x["z_sdss"])]
print("  DESI gives the lower of the two in %d of %d" % (len(lo), len(rows)))
# picture
v = r[dis]
fig, ax = plt.subplots(figsize=(9.5, 4.6), dpi=150)
b = np.arange(np.log(1.01), np.log(1.9), 0.0025)
ax.hist(np.exp(v), bins=np.exp(b), color="#4C78A8", edgecolor="none")
for d, x, y in sorted(pairs):
    if np.log(1.01) < d < np.log(1.9):
        ax.axvline(np.exp(d), color="#bbbbbb", lw=.5, zorder=0)
for val, lab in ((1.7612, "[O II] read as H-alpha\n108 pairs, 3.4 expected"),
                 (1.0121, "[O III] 4959 / 5007\n36, 10 expected"),
                 (1.3425, "[O II] / [O III]\n21, 5 expected")):
    ax.annotate(lab, xy=(val, np.histogram(np.exp(v), bins=np.exp(b))[0].max() * .0 + 4),
                xytext=(val, 52 if val > 1.5 else 72), ha="center", fontsize=7.5,
                arrowprops=dict(arrowstyle="-", color="#C44E52", lw=1), color="#C44E52")
ax.set_xlabel("(1+z) of the higher answer divided by (1+z) of the lower one")
ax.set_ylabel("clean disagreeing galaxies")
ax.set_title("2,260 galaxies where DESI and SDSS disagree and both call the measurement good\n"
             "grey lines: every ratio a swap of two named lines would give", fontsize=9)
ax.set_ylim(0, 95); ax.set_xlim(1.0, 1.9)
for s in ("top", "right"): ax.spines[s].set_visible(False)
fig.tight_layout(); fig.savefig("fig/gal_fingerprint.png")
print("wrote fig/gal_fingerprint.png")
