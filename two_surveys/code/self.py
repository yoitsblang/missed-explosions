"""One survey against itself.

DESI observed many quasars more than once. Every row of desi_qso.csv is a
DESI DR1 spectrum with redshift_warning = 0. Rows that share a position to
the last decimal place are the same object measured again, by the same
telescope, through the same pipeline, passed clean by the same flag both
times. Where those two answers differ, no position match and no second
survey can be blamed.

Fixed in Sky Hunt/joinz/RULES.md entry 11 before this was run. The three
counts the entry quotes (198, 99, median 0.000124) were seen first and are
labelled there as a count. The fingerprint test below was not.
"""
import os, sys, itertools
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pairs as P
from swap import LINES, TOL

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    ra, de, z = P.read(os.path.join(HERE, "desi_qso.csv"))
    print("DESI DR1 quasar spectra with a clean redshift: %d" % len(ra))

    o = np.lexsort((de, ra))
    ras, des, zs = ra[o], de[o], z[o]
    same = (np.diff(ras) == 0) & (np.diff(des) == 0)
    i = np.flatnonzero(same)
    za, zb = zs[i], zs[i + 1]
    print("pairs of rows sharing a position exactly: %d" % len(i))

    # how many positions carry more than two rows
    uniq_pos = len(np.unique(np.stack([ras[i], des[i]]), axis=1)[0])
    print("  they sit on %d distinct positions" % uniq_pos)

    exact = int((za == zb).sum())
    print("  pairs whose two redshifts are exactly equal: %d (%.2f%%)"
          % (exact, 100.0 * exact / len(i)))
    if exact > 0.9 * len(i):
        print("  VOID: these are the same spectrum served twice.")
        return

    d = np.abs(za - zb) / (1.0 + np.minimum(za, zb))
    for cut in (0.01, 0.10, 0.30):
        print("  differ by more than %4.0f%%: %5d (%.3f%%)"
              % (100 * cut, int((d > cut).sum()), 100 * (d > cut).mean()))

    # is the repeated-position set spread over the sky?
    sel = d > 0.01
    print("\nthe %d disagreeing repeats span RA %.1f to %.1f and "
          "declination %.1f to %.1f"
          % (int(sel.sum()), ras[i][sel].min(), ras[i][sel].max(),
             des[i][sel].min(), des[i][sel].max()))
    h, _ = np.histogram(ras[i][sel], bins=12, range=(0, 360))
    print("in twelve bands of right ascension:", h.tolist())
    hall, _ = np.histogram(ras[i], bins=12, range=(0, 360))
    print("all repeats, same bands:           ", hall.tolist())

    # ---- the test ----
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
    print("\nratios a line swap would give (within %.1f%%):" % (100 * TOL))
    for n, q, nm in rows[:12]:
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
    beat = sum(1 for x in tot if x >= int(hit.sum()))
    print("control: 500 made-up sets of %d ratios catch a median of %d, "
          "at most %d; the real list catches %d (beaten %d of 500)"
          % (len(plist), tot[250], tot[-1], int(hit.sum()), beat))

    for cut in (0.10, 0.30):
        big = d[sel] > cut
        if big.sum():
            print("  of the %4d repeats differing by more than %.2f, %4d "
                  "(%4.1f%%) sit on a named swap"
                  % (int(big.sum()), cut, int((hit & big).sum()),
                     100.0 * (hit & big).sum() / big.sum()))

    with open(os.path.join(HERE, "self_disagree.csv"), "w", newline="\n") as f:
        f.write("ra,dec,z_first,z_second,difference,ratio,named_swap\n")
        idx = np.flatnonzero(sel)
        for n, k in enumerate(idx):
            nm = ""
            for q, name in plist:
                if abs(r[n] / q - 1.0) < TOL:
                    nm = name
                    break
            f.write("%.6f,%.6f,%.5f,%.5f,%.5f,%.4f,%s\n"
                    % (ras[i][k], des[i][k], za[k], zb[k], d[k], r[n], nm))
    print("wrote self_disagree.csv: %d rows" % int(sel.sum()))


main()
