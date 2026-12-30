"""Which survey is right? The shape of the object in SDSS imaging votes.

Rule fixed in Sky Hunt/joinz/RULES.md entry 9, before the photometry was
pulled. The rule never sees a redshift or a survey name; it sees type,
psfMag_r and modelMag_r only.
"""
import io, os, sys, math
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pairs import read, match
from swap import LINES

HERE = os.path.dirname(os.path.abspath(__file__))
TOL = 0.004
RATIOS = []
for a in LINES:
    for b in LINES:
        q = LINES[a] / LINES[b]
        if 1.0 < q <= 6.0:
            RATIOS.append((q, "%s as %s" % (a, b)))


def read_photo():
    cols = []
    for i in range(4):
        a = np.loadtxt(os.path.join(HERE, "sdss_photo_%d.csv" % i),
                       delimiter=",", skiprows=1)
        cols.append(a)
    return np.vstack(cols)


def shape(ptype, psf_r, model_r):
    """1 = resolved, -1 = point, 0 = undecided. No redshift enters here."""
    out = np.zeros(len(ptype), dtype=np.int8)
    diff = psf_r - model_r
    res = (ptype == 3) & (diff > 0.3)
    pnt = (ptype == 6) | (diff < 0.1)
    out[res & ~pnt] = 1
    out[pnt & ~res] = -1
    # a row that satisfies both stays 0, undecided, as the rule says
    return out


def wilson(k, n):
    if n == 0:
        return (0.0, 0.0, 0.0)
    p = k / n
    z = 1.959964
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (p, c - h, c + h)


def named(r):
    best = None
    for q, nm in RATIOS:
        if abs(r - q) < TOL * q and (best is None or abs(r - q) < best[0]):
            best = (abs(r - q), nm)
    return "" if best is None else best[1]


def main():
    dra, dde, dz = read(os.path.join(HERE, "desi_qso.csv"))
    P = read_photo()
    sra, sde, sz, sw = P[:, 0], P[:, 1], P[:, 2], P[:, 3]
    ptype, psf_r, mod_r = P[:, 4], P[:, 5], P[:, 6]
    print("DESI clean quasars %d, SDSS quasar spectra with imaging %d"
          % (len(dra), len(sra)), flush=True)

    idx = match(dra, dde, sra, sde)
    ok = idx >= 0
    j = idx[ok]
    z1 = dz[ok]              # DESI
    z2 = sz[j]               # SDSS
    good = (z1 > 0) & (z2 > 0) & (mod_r[j] > 0) & (psf_r[j] > 0) & (mod_r[j] < 30)
    z1, z2 = z1[good], z2[good]
    jj = j[good]
    sh = shape(ptype[jj], psf_r[jj], mod_r[jj])
    mr = mod_r[jj]
    zw = sw[jj]
    n = len(z1)
    print("matched pairs with usable imaging: %d" % n, flush=True)
    print("  shape: resolved %d, point %d, undecided %d"
          % (int((sh == 1).sum()), int((sh == -1).sum()), int((sh == 0).sum())),
          flush=True)

    hi = np.maximum(z1, z2)
    lo = np.minimum(z1, z2)
    d = (1 + hi) / (1 + lo) - 1.0
    window = (hi > 1.5) & (lo < 0.5)
    dis = (d > 0.10) & window
    agree = (d < 0.01)

    print("\n--- the control: how often the rule is wrong on pairs that agree ---",
          flush=True)
    c1 = agree & (lo > 1.5) & (mr < 19.5)
    k1 = int((sh[c1] == 1).sum())
    p1, l1, h1 = wilson(k1, int(c1.sum()))
    print("agreeing at z>1.5, brighter than 19.5: called resolved %d of %d = "
          "%.2f%% [%.2f-%.2f]" % (k1, int(c1.sum()), 100 * p1, 100 * l1, 100 * h1),
          flush=True)
    c2 = agree & (hi < 0.5) & (mr > 18.0)
    k2 = int((sh[c2] == -1).sum())
    p2, l2, h2 = wilson(k2, int(c2.sum()))
    print("agreeing at z<0.5, fainter than 18.0: called point    %d of %d = "
          "%.2f%% [%.2f-%.2f]" % (k2, int(c2.sum()), 100 * p2, 100 * l2, 100 * h2),
          flush=True)

    print("\n--- the verdicts ---", flush=True)
    near = dis & (sh == 1) & (mr < 19.5)
    far = dis & (sh == -1) & (mr > 18.0)
    und = dis & ~near & ~far
    print("pairs in the window (one above 1.5, one below 0.5, disagreeing): %d"
          % int(dis.sum()), flush=True)
    print("  picture favours the NEARER redshift: %d" % int(near.sum()), flush=True)
    print("  picture favours the FARTHER redshift: %d" % int(far.sum()), flush=True)
    print("  undecided: %d" % int(und.sum()), flush=True)

    desi_hi = z1 > z2
    print("\n  of the %d where the nearer is favoured, DESI is the high one in %d"
          % (int(near.sum()), int((near & desi_hi).sum())), flush=True)
    print("  of the %d where the farther is favoured, DESI is the high one in %d"
          % (int(far.sum()), int((far & desi_hi).sum())), flush=True)
    print("\n  clean on the SDSS side too (zWarning 0): nearer %d, farther %d"
          % (int((near & (zw == 0)).sum()), int((far & (zw == 0)).sum())), flush=True)

    out = os.path.join(HERE, "verdicts.csv")
    with io.open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write("ra,dec,z_desi,z_sdss,difference,sdss_zwarning,sdss_type,"
                "psfmag_r,modelmag_r,picture_says,favoured_redshift,"
                "which_survey_is_favoured,likely_swapped_lines\n")
        sel = np.where(dis)[0]
        order = sel[np.argsort(-d[sel])]
        for t in order:
            if near[t]:
                says, fav = "resolved", float(lo[t])
            elif far[t]:
                says, fav = "point", float(hi[t])
            else:
                says, fav = "undecided", float("nan")
            if says == "undecided":
                who = ""
            else:
                who = "DESI" if abs(z1[t] - fav) < abs(z2[t] - fav) else "SDSS"
            f.write("%.6f,%.6f,%.5f,%.5f,%.4f,%d,%d,%.3f,%.3f,%s,%s,%s,%s\n"
                    % (sra[jj[t]], sde[jj[t]], z1[t], z2[t], d[t], int(zw[t]),
                       int(ptype[jj[t]]), psf_r[jj[t]], mr[t], says,
                       "" if says == "undecided" else "%.5f" % fav, who,
                       named(float((1 + hi[t]) / (1 + lo[t])))))
    print("\nwrote verdicts.csv with %d rows" % int(dis.sum()), flush=True)


if __name__ == "__main__":
    main()
