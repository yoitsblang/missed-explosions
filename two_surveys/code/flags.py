"""Does a survey's own quality flag catch the cases where the two
surveys disagree about a quasar's distance?

Matches every clean DESI DR1 quasar against EVERY SDSS quasar spectrum,
flagged and not, with the same matcher as pairs.py, then splits the
answer by the SDSS flag. Pre-registered in Sky Hunt/joinz/RULES.md,
entries 7 and 8, before any number here was read.
"""
import io, os, sys, math
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pairs import read, match, DIS
from swap import LINES as FEAT

HERE = os.path.dirname(os.path.abspath(__file__))
TOL = 0.004


def read_sdss_flags():
    ras, des, zs, ws = [], [], [], []
    for i in range(4):
        a = np.loadtxt(os.path.join(HERE, "sdss_flag_%d.csv" % i),
                       delimiter=",", skiprows=1, usecols=(0, 1, 2, 3))
        ras.append(a[:, 0]); des.append(a[:, 1])
        zs.append(a[:, 2]); ws.append(a[:, 3].astype(np.int64))
    return (np.concatenate(ras), np.concatenate(des),
            np.concatenate(zs), np.concatenate(ws))


def wilson(k, n):
    if n == 0:
        return (0.0, 0.0, 0.0)
    p = k / n
    z = 1.959964
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (p, c - h, c + h)


def swapped(r):
    """Does this ratio of (1+z) match a pair of the known lines?"""
    names = sorted(FEAT)
    best = None
    for i in range(len(names)):
        for j in range(len(names)):
            if i == j:
                continue
            q = FEAT[names[i]] / FEAT[names[j]]
            if q <= 1.0 or q > 6.0:
                continue
            if abs(r - q) < TOL * q:
                if best is None or abs(r - q) < best[0]:
                    best = (abs(r - q), names[i] + " as " + names[j])
    return None if best is None else best[1]


def main():
    dra, dde, dz = read(os.path.join(HERE, "desi_qso.csv"))
    sra, sde, sz, sw = read_sdss_flags()
    print("DESI clean quasars: %d" % len(dra), flush=True)
    print("SDSS quasar spectra, every flag: %d (clean %d)"
          % (len(sra), int((sw == 0).sum())), flush=True)

    idx = match(dra, dde, sra, sde)
    ok = idx >= 0
    z1 = dz[ok]
    j = idx[ok]
    z2 = sz[j]
    w2 = sw[j]
    good = (z1 > 0) & (z2 > 0)
    z1, z2, w2 = z1[good], z2[good], w2[good]
    n = len(z1)
    print("matched pairs: %d" % n, flush=True)

    rat = (1.0 + np.maximum(z1, z2)) / (1.0 + np.minimum(z1, z2))
    d = rat - 1.0
    clean = (w2 == 0)
    print("  of which SDSS clean: %d, SDSS flagged: %d"
          % (int(clean.sum()), int((~clean).sum())), flush=True)
    print("  GUARD: clean half against the old 353,062 -> %+.2f%%"
          % (100.0 * (clean.sum() - 353062) / 353062.0), flush=True)

    print("\n--- disagreement rate by SDSS flag ---", flush=True)
    rows = []
    for name, thr in ((">1%", 0.01), (">10%", 0.10), (">30%", 0.30)):
        a = int((d[clean] > thr).sum()); na = int(clean.sum())
        b = int((d[~clean] > thr).sum()); nb = int((~clean).sum())
        pa, loa, hia = wilson(a, na)
        pb, lob, hib = wilson(b, nb)
        print("%-5s clean %6d/%7d = %.4f%% [%.4f-%.4f]   flagged %6d/%7d = %.4f%% [%.4f-%.4f]   ratio %.2f"
              % (name, a, na, 100 * pa, 100 * loa, 100 * hia,
                 b, nb, 100 * pb, 100 * lob, 100 * hib,
                 (pb / pa) if pa > 0 else float('nan')), flush=True)
        rows.append((name, a, na, b, nb))

    print("\n--- what a person who cuts on the flags still inherits ---", flush=True)
    for name, a, na, b, nb in rows:
        tot = a + b
        print("%-5s serious disagreements in the whole matched set: %d; "
              "%d of them (%.1f%%) have both flags clean"
              % (name, tot, a, 100.0 * a / tot if tot else 0), flush=True)

    print("\n--- line swaps inside each half (>10%% cases) ---", flush=True)
    for label, m in (("clean", clean), ("flagged", ~clean)):
        sel = m & (d > 0.10)
        hits = 0
        for r in rat[sel]:
            if swapped(float(r)):
                hits += 1
        k = int(sel.sum())
        p, lo, hi = wilson(hits, k)
        print("%-8s %d serious cases, %d on a line ratio = %.1f%% [%.1f-%.1f]"
              % (label, k, hits, 100 * p, 100 * lo, 100 * hi), flush=True)

    np.save(os.path.join(HERE, "flag_pairs.npy"),
            np.vstack([z1, z2, w2.astype(np.float64)]))
    print("\nsaved flag_pairs.npy", flush=True)


if __name__ == "__main__":
    main()
