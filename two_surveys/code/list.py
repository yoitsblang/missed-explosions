"""Write out the quasars the two surveys disagree about, with positions,
both redshifts, and the pair of lines that were swapped where the ratio
says so. This is the list somebody else can check."""
import io, os, math, itertools
import numpy as np
from pairs import read, read_many, match, HERE

LINES = {"Lyb+OVI": 1033.8, "Lya": 1215.67, "SiIV": 1399.8, "CIV": 1549.5,
         "HeII": 1640.4, "CIII]": 1908.7, "MgII": 2799.1, "[OII]": 3727.4,
         "Hbeta": 4861.3, "[OIII]": 5006.8, "Halpha": 6562.8}
TOL = 0.004
DIS = 0.01


def main():
    ra1, de1, z1 = read(os.path.join(HERE, "desi_qso.csv"))
    sd = sorted(os.path.join(HERE, f) for f in os.listdir(HERE)
                if f.startswith("sdss_qso_") and f.endswith(".csv")
                and f[len("sdss_qso_"):-4].isdigit())
    ra2, de2, z2 = read_many(sd)
    print("matching", flush=True)
    j = match(ra1, de1, ra2, de2)
    ok = j >= 0
    ra, dec = ra1[ok], de1[ok]
    zd, zs = z1[ok], z2[j[ok]]
    d = np.abs(zd - zs) / (1.0 + zs)
    sel = d > DIS
    print("pairs %d, disagreeing %d" % (ok.sum(), sel.sum()), flush=True)

    pairs = []
    for (n1, l1), (n2, l2) in itertools.combinations(LINES.items(), 2):
        hi, lo = (l1, l2) if l1 > l2 else (l2, l1)
        nm = ("%s and %s" % (n1, n2)) if l1 > l2 else ("%s and %s" % (n2, n1))
        if hi / lo <= 6:
            pairs.append((hi / lo, nm))

    f = io.open(os.path.join(HERE, "disagree_list.csv"), "w",
                encoding="utf-8", newline="\n")
    f.write("ra,dec,z_desi,z_sdss,difference,likely_swapped_lines,"
            "which_is_higher\n")
    idx = np.where(sel)[0]
    order = idx[np.argsort(-d[idx])]
    nnamed = 0
    for i in order:
        r = (1.0 + zd[i]) / (1.0 + zs[i])
        rr = r if r > 1 else 1.0 / r
        nm = ""
        for ratio, name in pairs:
            if abs(rr / ratio - 1.0) < TOL:
                nm = name
                break
        if nm:
            nnamed += 1
        f.write("%.6f,%.6f,%.5f,%.5f,%.4f,%s,%s\n" %
                (ra[i], dec[i], zd[i], zs[i], d[i], nm,
                 "DESI" if zd[i] > zs[i] else "SDSS"))
    f.close()
    print("wrote disagree_list.csv, %d rows, %d with a named swap" %
          (len(order), nnamed), flush=True)


main()
