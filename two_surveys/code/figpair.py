import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.image as mpimg

HERE = os.path.dirname(os.path.abspath(__file__))
P = [("cut_j2102.jpg", "SDSS J210200.43+000501.9",
      "DESI says redshift 2.12\nthe picture says 0.33"),
     ("cut_j1347.jpg", "SDSS J134748.07+404632.6",
      "DESI says redshift 1.99\nthe picture says 0.27")]

fig, ax = plt.subplots(1, 2, figsize=(9.2, 5.2), facecolor="#07090d")
for a, (f, name, say) in zip(ax, P):
    a.imshow(mpimg.imread(os.path.join(HERE, f)))
    a.set_xticks([]); a.set_yticks([])
    for s in a.spines.values():
        s.set_color("#e08a3c"); s.set_linewidth(2.4)
    a.set_title(name, color="#e9eef5", fontsize=11.5, pad=9)
    a.text(0.5, -0.09, say, transform=a.transAxes, ha="center", va="top",
           color="#b9c4d2", fontsize=10.5, linespacing=1.45)
fig.suptitle("Two quasars in the distance range used to measure the "
             "expanding universe.\nBoth are nearby galaxies.",
             color="#f2f5f9", fontsize=13.5, y=0.985, linespacing=1.4)
fig.text(0.5, 0.035,
         "47 arcseconds across. DESI Legacy Imaging Surveys, "
         "NOIRLab/NSF/AURA", ha="center", color="#8795a6", fontsize=9)
fig.subplots_adjust(left=0.03, right=0.97, top=0.80, bottom=0.17, wspace=0.08)
out = os.path.join(HERE, "fig", "forest_two.png")
os.makedirs(os.path.dirname(out), exist_ok=True)
fig.savefig(out, dpi=165, facecolor="#07090d")
print(out)
