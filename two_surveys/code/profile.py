"""The deciding test. The C IV excess could be the camera seam, or it
could simply be that quasars at that redshift are hard (Lyman alpha and
C IV can be swapped for one another, which is a known failure).

Those two say different things. If it is the seam, the disagreement rate
rises inside the seam wavelengths and falls back immediately outside. If
it is the redshift, the rate is just as high on both sides of the seam.

So: plot the disagreement rate against where the line actually lands,
in steps of 100 angstrom, and look at the shape.
"""
import os, math
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
LINES = {"CIV": 1549.5, "Lya": 1215.67, "CIII]": 1908.7, "MgII": 2799.1}
SEAMS = {"DESI": [(5660, 5930), (7420, 7720)], "SDSS": [(5650, 6350)]}


def main():
    a = np.load(os.path.join(HERE, "pair_z.npy"))
    zd, zs, dis = a[0], a[1], a[2] > 0.5
    for line, L in LINES.items():
        print("\n=== %s, where it lands in the SDSS spectrum "
              "(seam 5650-6350) ===" % line)
        w = L * (1.0 + zs)
        lo, hi = 4200, 8600
        step = 100
        rows = []
        for a0 in range(lo, hi, step):
            m = (w >= a0) & (w < a0 + step)
            n = int(m.sum())
            if n < 150:
                continue
            d = int(dis[m].sum())
            rows.append((a0, n, d, 100.0 * d / n))
        if not rows:
            print("  too few")
            continue
        # baseline: the bins that are NOT inside any seam of either survey
        def inseam(a0):
            c = a0 + step / 2
            for bands in SEAMS.values():
                for s, e in bands:
                    if s <= c <= e:
                        return True
            return False
        out = [r for r in rows if not inseam(r[0])]
        tn = sum(r[1] for r in out)
        td = sum(r[2] for r in out)
        base = td / tn if tn else 0
        print("  baseline away from both seams: %.3f%% (%d of %d)" %
              (100 * base, td, tn))
        for a0, n, d, p in rows:
            star = ""
            for nm, bands in SEAMS.items():
                for s, e in bands:
                    if s <= a0 + step / 2 <= e:
                        star = " <- %s seam" % nm
            bar = "#" * min(60, int(p * 8))
            exp = base * n
            sig = (d - exp) / math.sqrt(max(exp * (1 - base), 1e-9))
            print("  %5d-%5d A  %6d pairs  %6.3f%%  %+6.1f s  %s%s" %
                  (a0, a0 + step, n, p, sig, bar, star))


main()
