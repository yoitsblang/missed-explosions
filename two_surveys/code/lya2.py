"""The forest-sample crossings, decided by the picture rule as validated.

A count made after the fact (lya.py) found quasars the two surveys place
on opposite sides of z = 1.77, the line that decides whether an object
goes into the Lyman-alpha forest sample. This script runs the half of
the shape rule whose error rate was measured, on exactly the objects it
was measured on: resolved, and brighter than modelMag_r 19.5, one row
per SDSS object. Nothing is loosened to get more.
"""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pairs import read, match
from verdict import read_photo, shape, named

HERE = os.path.dirname(os.path.abspath(__file__))
CUT = 1.77
BRIGHT = 19.5


def main():
    ra1, de1, z1 = read(os.path.join(HERE, "desi_qso.csv"))
    S = read_photo()
    j = match(ra1, de1, S[:, 0], S[:, 1])
    ok = j >= 0
    jj = j[ok]
    zd = z1[ok]
    zs, zw, typ, psf, mod = S[jj, 2], S[jj, 3], S[jj, 4], S[jj, 5], S[jj, 6]
    ra, dec = S[jj, 0], S[jj, 1]

    good = (zd > 0) & (zs > 0) & (psf > 0) & (mod > 0) & (mod < 30)
    d = np.abs(zd - zs) / (1.0 + zs)

    # one row per SDSS object, the worst disagreement, as in verdict2.py
    order = np.argsort(-d)
    seen = set()
    keep = np.zeros(len(d), dtype=bool)
    for t in order.tolist():
        if not good[t]:
            continue
        k = int(jj[t])
        if k not in seen:
            seen.add(k)
            keep[t] = True

    clean = zw == 0
    ind = zd >= CUT
    ins = zs >= CUT
    cross = keep & clean & (d > 0.01) & (ind != ins)
    print("unique SDSS objects whose two redshifts fall on opposite sides "
          "of z = %.2f, both flags clean: %d" % (CUT, int(cross.sum())))

    sh = shape(typ.astype(int), psf, mod)
    dec_set = cross & (sh == 1) & (mod < BRIGHT)
    print("of those, resolved AND brighter than modelMag_r %.1f, which is "
          "where the 0.074%% error rate was measured: %d"
          % (BRIGHT, int(dec_set.sum())))

    r = (1.0 + zd) / (1.0 + zs)
    r = np.where(r < 1.0, 1.0 / r, r)
    rows = sorted(np.flatnonzero(dec_set).tolist(), key=lambda i: -max(zd[i], zs[i]))

    print("\n  ra          dec         z_DESI   z_SDSS   model_r  psf-model  "
          "swap                 wrong one  who puts it in the forest")
    for i in rows:
        print("  %10.6f  %+10.6f  %7.4f %7.4f  %6.2f   %5.2f    %-20s %-6s %s"
              % (ra[i], dec[i], zd[i], zs[i], mod[i], psf[i] - mod[i],
                 named(r[i]) or "-", "DESI" if zd[i] > zs[i] else "SDSS",
                 "DESI" if zd[i] >= CUT else "SDSS"))

    desi_in = [i for i in rows if zd[i] >= CUT]
    print("\nobjects the rule decides against DESI that DESI's own redshift "
          "puts into the Lyman-alpha forest range: %d" % len(desi_in))
    sdss_in = [i for i in rows if zs[i] >= CUT]
    print("objects the rule decides against SDSS that SDSS's redshift puts "
          "into that range: %d" % len(sdss_in))

    with open(os.path.join(HERE, "lya_decided.csv"), "w", newline="\n") as f:
        f.write("ra,dec,z_desi,z_sdss,modelmag_r,psfmag_r,sdss_type,"
                "named_swap,which_is_wrong,who_puts_it_in_forest\n")
        for i in rows:
            f.write("%.6f,%.6f,%.5f,%.5f,%.3f,%.3f,%d,%s,%s,%s\n"
                    % (ra[i], dec[i], zd[i], zs[i], mod[i], psf[i],
                       int(typ[i]), named(r[i]),
                       "DESI" if zd[i] > zs[i] else "SDSS",
                       "DESI" if zd[i] >= CUT else "SDSS"))
    print("wrote lya_decided.csv: %d rows" % len(rows))


main()
