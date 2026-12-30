"""The same self-test, run on SDSS. RULES.md entry 11, third note.

Every part that can be identical to the DESI run is identical: the
pairing into consecutive rows of the same object, the thresholds, the
eleven-line list, the 0.4 per cent tolerance and the 500 made-up sets.
The one difference, named in the rules before this ran: SDSS's repeats
come from its own object identifier, DESI's from identical coordinates.
"""
import os, sys, io, itertools
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from swap import LINES, TOL

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    # bestObjID is a 19 digit integer. numpy.loadtxt would read it as a
    # float64, which cannot hold more than about 16 digits, so different
    # objects would be rounded to the same value and glued into pairs
    # that are not pairs. Read with csv and keep it an integer.
    import csv
    ra_l, dec_l, z_l, prim_l, oid_l, inst_l, mjd_l = [], [], [], [], [], [], []
    for i in range(6):
        f = os.path.join(HERE, "sdss_rep2_%d.csv" % i)
        if not os.path.exists(f):
            continue
        n = 0
        with io.open(f, encoding="utf-8") as h:
            rd = csv.reader(h)
            next(rd)
            for row in rd:
                ra_l.append(float(row[0])); dec_l.append(float(row[1]))
                z_l.append(float(row[2])); prim_l.append(int(row[3]))
                oid_l.append(int(row[4]))
                inst_l.append(row[5]); mjd_l.append(float(row[6]))
                n += 1
        print("  %-18s %7d" % (os.path.basename(f), n), flush=True)
    ra = np.array(ra_l); dec = np.array(dec_l); z = np.array(z_l)
    prim = np.array(prim_l); oid = np.array(oid_l, dtype=np.int64)
    inst = np.array(inst_l); mjd = np.array(mjd_l)
    A = ra
    print("SDSS quasar spectra sharing an object with another: %d" % len(ra))
    print("distinct objects: %d" % len(np.unique(oid)))

    # sort by object only, keeping the file order inside each object, so
    # the pairing matches the DESI run exactly. Sorting by redshift as
    # well would pair each spectrum with its nearest neighbour in z and
    # make SDSS look better than a like-for-like comparison.
    o = np.argsort(oid, kind="stable")
    oids, zs, prims = oid[o], z[o], prim[o]
    insts, mjds = inst[o], mjd[o]
    same = np.diff(oids) == 0
    i = np.flatnonzero(same)
    za, zb = zs[i], zs[i + 1]
    print("pairs: %d" % len(i))

    exact = int((za == zb).sum())
    print("  pairs with exactly the same redshift: %d (%.2f%%)"
          % (exact, 100.0 * exact / len(i)))

    d = np.abs(za - zb) / (1.0 + np.minimum(za, zb))
    for cut in (0.01, 0.10, 0.30):
        print("  differ by more than %4.0f%%: %5d (%.3f%%)"
              % (100 * cut, int((d > cut).sum()), 100 * (d > cut).mean()))
    print("  median difference over all pairs: %.6f" % float(np.median(d)))

    sel = d > 0.01
    if sel.sum() == 0:
        print("nothing to fingerprint")
        return
    r = (1.0 + za[sel]) / (1.0 + zb[sel])
    r = np.where(r < 1.0, 1.0 / r, r)

    plist = []
    for (n1, l1), (n2, l2) in itertools.combinations(LINES.items(), 2):
        q = (l1 / l2) if l1 > l2 else (l2 / l1)
        nm = ("%s/%s" % (n1, n2)) if l1 > l2 else ("%s/%s" % (n2, n1))
        if 1.0 < q <= 6.0:
            plist.append((q, nm))
    plist.sort()

    hit = np.zeros(len(r), dtype=bool)
    rows = []
    for q, nm in plist:
        m = np.abs(r / q - 1.0) < TOL
        n = int(m.sum())
        if n >= 3:
            rows.append((n, q, nm))
        hit |= m
    rows.sort(reverse=True)
    print("\nratios a line swap would give:")
    for n, q, nm in rows[:10]:
        print("  %-18s ratio %.4f  %4d pairs  %5.1f%%"
              % (nm, q, n, 100.0 * n / len(r)))
    print("\nexplained by one named swap: %d of %d (%.1f%%)"
          % (int(hit.sum()), len(r), 100.0 * hit.mean()))

    rng = np.random.default_rng(20261230)
    qs = np.array([q for q, _ in plist])
    tot = []
    for _ in range(500):
        fakes = []
        while len(fakes) < len(plist):
            f = float(rng.uniform(1.02, 6.0))
            if np.any(np.abs(f / qs - 1.0) < 3 * TOL):
                continue
            fakes.append(f)
        m = np.zeros(len(r), dtype=bool)
        for f in fakes:
            m |= np.abs(r / f - 1.0) < TOL
        tot.append(int(m.sum()))
    tot.sort()
    print("control: 500 made-up sets of %d ratios catch a median of %d, "
          "at most %d; the real list catches %d (beaten %d of 500)"
          % (len(plist), tot[250], tot[-1], int(hit.sum()),
             sum(1 for x in tot if x >= int(hit.sum()))))

    for cut in (0.10, 0.30):
        big = d[sel] > cut
        if big.sum():
            print("  of the %4d pairs differing by more than %.2f, %4d "
                  "(%4.1f%%) sit on a named swap"
                  % (int(big.sum()), cut, int((hit & big).sum()),
                     100.0 * (hit & big).sum() / big.sum()))

    # does the published row differ from the unpublished one more often?
    pa, pb = prims[i][sel], prims[i + 1][sel]
    print("\nof the %d disagreeing pairs, %d are a published spectrum "
          "against an unpublished one" % (int(sel.sum()), int((pa != pb).sum())))
    ia, ib = insts[i], insts[i + 1]
    for nm, m in (("both the same spectrograph", ia == ib),
                  ("two different spectrographs", ia != ib)):
        n = int(m.sum())
        if n:
            print("  %-28s %7d pairs | differ >1%%: %5d (%.3f%%) | "
                  ">10%%: %5d (%.3f%%)"
                  % (nm, n, int((d[m] > 0.01).sum()), 100 * (d[m] > 0.01).mean(),
                     int((d[m] > 0.10).sum()), 100 * (d[m] > 0.10).mean()))
    print("  median days between the two observations: %.0f"
          % float(np.median(np.abs(mjds[i] - mjds[i + 1]))))

    with open(os.path.join(HERE, "sdss_self_disagree.csv"), "w",
              newline="\n") as f:
        f.write("ra,dec,z_a,z_b,difference,ratio,named_swap\n")
        idx = np.flatnonzero(sel)
        for n, k in enumerate(idx):
            nm = ""
            for q, name in plist:
                if abs(r[n] / q - 1.0) < TOL:
                    nm = name
                    break
            f.write("%.6f,%.6f,%.5f,%.5f,%.5f,%.4f,%s\n"
                    % (ra[o][i[k]], dec[o][i[k]], za[k], zb[k], d[k], r[n], nm))
    print("wrote sdss_self_disagree.csv")


main()
