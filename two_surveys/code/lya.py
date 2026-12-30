"""A count, not a test. Written after the pairs were already in hand, so
it is described as a count and nothing is claimed to have been predicted.

DESI's Lyman-alpha forest measurement uses quasars above z = 1.77: the
light of each one, blueward of its Lyman-alpha line, is read as a core
sample of the hydrogen between us and it. Which quasars go in is decided
by the pipeline redshift. So a disagreement that crosses z = 1.77 is not
a disagreement about a number, it is a disagreement about whether the
object belongs in the sample at all.
"""
import os, itertools
import numpy as np
from swap import LINES, TOL

HERE = os.path.dirname(os.path.abspath(__file__))
CUT = 1.77


def swap_hit(r):
    plist = []
    for (n1, l1), (n2, l2) in itertools.combinations(LINES.items(), 2):
        q = (l1 / l2) if l1 > l2 else (l2 / l1)
        nm = ("%s/%s" % (n1, n2)) if l1 > l2 else ("%s/%s" % (n2, n1))
        if 1.0 < q <= 6.0:
            plist.append((q, nm))
    hit = np.zeros(len(r), dtype=bool)
    which = np.full(len(r), "", dtype=object)
    for q, nm in sorted(plist):
        m = np.abs(r / q - 1.0) < TOL
        hit |= m
        for k in np.flatnonzero(m):
            if not which[k]:
                which[k] = nm
    return hit, which


def main():
    a = np.load(os.path.join(HERE, "flag_pairs.npy"))
    zd, zs, zw = a[0], a[1], a[2]
    clean = zw == 0
    print("pairs: %d, of which clean on the SDSS side: %d"
          % (len(zd), int(clean.sum())))

    d = np.abs(zd - zs) / (1.0 + zs)
    dis = d > 0.01

    ind = (zd >= CUT)          # DESI would put it in the forest sample
    ins = (zs >= CUT)          # SDSS would not, or would
    cross = ind != ins

    print("\nquasars the two surveys place on opposite sides of z = %.2f:" % CUT)
    for name, sel in (("all pairs", np.ones(len(zd), bool)),
                      ("both flags clean", clean)):
        n = int((cross & sel).sum())
        tot = int(sel.sum())
        print("  %-18s %5d of %6d  (%.3f%%)" % (name, n, tot, 100.0 * n / tot))

    sel = clean & cross
    print("\nof the %d clean crossings:" % int(sel.sum()))
    print("  DESI puts it in the forest sample, SDSS does not: %d"
          % int((sel & ind).sum()))
    print("  SDSS puts it in, DESI does not:                   %d"
          % int((sel & ~ind).sum()))

    r = (1.0 + zd[sel]) / (1.0 + zs[sel])
    r = np.where(r < 1.0, 1.0 / r, r)
    hit, which = swap_hit(r)
    print("  sit on a named line swap: %d of %d (%.1f%%)"
          % (int(hit.sum()), len(r), 100.0 * hit.mean()))

    names = {}
    for k in np.flatnonzero(hit):
        names[which[k]] = names.get(which[k], 0) + 1
    for nm, n in sorted(names.items(), key=lambda x: -x[1])[:8]:
        print("     %-18s %4d" % (nm, n))

    # how big is the sample this is a fraction of
    nlya = int((clean & ind).sum())
    print("\nfor scale: of the clean pairs, %d have a DESI redshift above "
          "%.2f, so the crossings where DESI is the one that puts the "
          "object in are %.2f%% of that set"
          % (nlya, CUT, 100.0 * int((sel & ind).sum()) / max(nlya, 1)))

    # the ones where the low answer is very low: those would be the worst
    low = sel & ind & (zs < 0.5)
    print("\nworst kind, DESI above %.2f while SDSS is below 0.5: %d"
          % (CUT, int(low.sum())))
    k = np.flatnonzero(low)
    for i in k[:10]:
        print("   DESI %.4f   SDSS %.4f" % (zd[i], zs[i]))

    with open(os.path.join(HERE, "lya_crossings.csv"), "w", newline="\n") as f:
        f.write("z_desi,z_sdss,who_puts_it_in,ratio,named_swap\n")
        idx = np.flatnonzero(sel)
        for n, i in enumerate(idx):
            f.write("%.5f,%.5f,%s,%.4f,%s\n"
                    % (zd[i], zs[i], "DESI" if ind[i] else "SDSS",
                       r[n], which[n] or ""))
    print("\nwrote lya_crossings.csv: %d rows" % int(sel.sum()))


main()
