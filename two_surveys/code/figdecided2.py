"""Pictures of the five objects entry 12 decides, from the Legacy Survey."""
import io, os, csv, sys, time
import urllib.request
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.image as mpimg

HERE = os.path.dirname(os.path.abspath(__file__))
CUT = ("https://www.legacysurvey.org/viewer/cutout.jpg?ra=%.6f&dec=%.6f"
       "&layer=ls-dr10&pixscale=0.262&size=120")

rows = list(csv.DictReader(io.open(os.path.join(HERE, "self_decided.csv"),
                                   encoding="utf-8")))
print("objects:", len(rows))
paths = []
for r in rows:
    ra, de = float(r["ra"]), float(r["dec"])
    p = os.path.join(HERE, "cut", "d_%.5f_%+.5f.jpg" % (ra, de))
    if not os.path.exists(p):
        for k in range(4):
            try:
                urllib.request.urlretrieve(CUT % (ra, de), p)
                break
            except Exception as e:
                print("retry", k + 1, e, flush=True)
                time.sleep(6)
    paths.append(p)
    print("  got", os.path.basename(p), os.path.getsize(p), "bytes", flush=True)

BG = "#0b0e13"
FG = "#f2f5f9"
n = len(rows)
fig, axes = plt.subplots(1, n, figsize=(2.55 * n, 4.15), facecolor=BG)
if n == 1:
    axes = [axes]
for ax, r, p in zip(axes, rows, paths):
    ax.set_facecolor(BG)
    try:
        ax.imshow(mpimg.imread(p))
    except Exception as e:
        ax.text(0.5, 0.5, "no image", color=FG, ha="center")
    ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values():
        s.set_color("#39414e")
    wrong, right = float(r["wrong"]), float(r["right"])
    ax.set_title("%s\n%.6f %+.6f" % (r["survey"], float(r["ra"]), float(r["dec"])),
                 color=FG, fontsize=9.5, pad=7)
    ax.set_xlabel("measured twice as\n%.3f and %.3f\nthe %.3f is wrong\n%s"
                  % (right, wrong, wrong, r["swap"].replace("Halpha", "H-alpha")),
                  color="#9aa5b4", fontsize=9, labelpad=7)
fig.suptitle("Five objects one survey measured twice and disagreed with itself, "
             "decided by their shape", color=FG, fontsize=13.5, y=0.985)
fig.text(0.5, 0.016,
         "31 arcseconds a side. A quasar at the larger redshift would be a point of light; every one of these is a "
         "resolved galaxy brighter than r = 19.5.\nRule and its 0.074 % error rate fixed before the images were "
         "fetched. Pictures: DESI Legacy Imaging Surveys, NOIRLab/NSF/AURA.",
         color="#9aa5b4", fontsize=8.6, ha="center")
fig.subplots_adjust(left=0.02, right=0.98, top=0.845, bottom=0.30, wspace=0.12)
out = os.path.join(HERE, "fig", "decided_five.png")
fig.savefig(out, dpi=150, facecolor=BG)
print("wrote", out)
