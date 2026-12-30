"""The crossed test. Two surveys measured the same quasars with
spectrographs whose cameras are glued together at different wavelengths.
Where the two redshifts disagree, one of them is wrong. Does the
disagreement follow the glue?

Everything here was written down in Sky Hunt/joinz/RULES.md before the
match was run. One thread, small memory.
"""
import io, os, sys, math, random
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
FEAT = {"Lya": 1215.67, "CIV": 1549.5, "CIII]": 1908.7, "MgII": 2799.1,
        "[OII]": 3727.4, "4000break": 3950.0, "Hbeta": 4861.3,
        "[OIII]": 5006.8, "Halpha": 6562.8}
DESI_BANDS = [(5660.0, 5930.0), (7420.0, 7720.0)]
SDSS_BANDS = [(5650.0, 6350.0)]
RAD = 1.0 / 3600.0          # match radius, degrees
LONE = 3.0 / 3600.0         # must be the only one this close
DIS = 0.01                  # what counts as a disagreement


def read(path):
    """SkyServer puts a '#Table1' line before the header; ours does not.
    Skip everything up to and including the line that starts with 'ra'."""
    skip = 0
    with io.open(path, encoding="utf-8") as f:
        for i, line in enumerate(f):
            if line.lower().startswith("ra,"):
                skip = i + 1
                break
            if i > 5:
                break
    a = np.loadtxt(path, delimiter=",", skiprows=skip, usecols=(0, 1, 2))
    return a[:, 0], a[:, 1], a[:, 2]


def read_many(paths):
    ras, des, zs = [], [], []
    for p in paths:
        r, d, z = read(p)
        ras.append(r)
        des.append(d)
        zs.append(z)
    return np.concatenate(ras), np.concatenate(des), np.concatenate(zs)


def match(ra1, de1, ra2, de2):
    """Nearest neighbour inside RAD, unique inside LONE on both sides.
    Strips in declination, sorted in right ascension: no outside library."""
    h = LONE
    key2 = np.floor(de2 / h).astype(np.int64)
    order2 = np.argsort(key2, kind="stable")
    k2s = key2[order2]
    starts = {}
    uniq, first = np.unique(k2s, return_index=True)
    for u, f in zip(uniq.tolist(), first.tolist()):
        starts[u] = f
    ends = {}
    for u, f in zip(uniq.tolist(), np.append(first[1:], len(k2s)).tolist()):
        ends[u] = f

    out = np.full(len(ra1), -1, dtype=np.int64)
    for i in range(len(ra1)):
        k = int(math.floor(de1[i] / h))
        cand = []
        for kk in (k - 1, k, k + 1):
            if kk in starts:
                cand.append(order2[starts[kk]:ends[kk]])
        if not cand:
            continue
        c = np.concatenate(cand)
        cw = math.cos(math.radians(de1[i]))
        dra = (ra2[c] - ra1[i])
        dra = (dra + 180.0) % 360.0 - 180.0
        d2 = (dra * cw) ** 2 + (de2[c] - de1[i]) ** 2
        near = c[d2 < LONE * LONE]
        if len(near) != 1:
            continue                      # crowded: thrown away
        j = near[0]
        dra = (ra2[j] - ra1[i] + 180.0) % 360.0 - 180.0
        if (dra * cw) ** 2 + (de2[j] - de1[i]) ** 2 <= RAD * RAD:
            out[i] = j
    return out


def inband(z, bands):
    for lo, hi in bands:
        for L in FEAT.values():
            w = L * (1.0 + z)
            if lo <= w <= hi:
                return True
    return False


def flags(z, bands):
    return np.array([inband(float(x), bands) for x in z])


def rate(dis, sel):
    n = int(sel.sum())
    d = int(dis[sel].sum())
    return d, n, (d / n if n else float("nan"))


def sigma(d_in, n_in, p_out):
    exp = p_out * n_in
    if exp <= 0:
        return float("nan")
    return (d_in - exp) / math.sqrt(exp * (1 - p_out))


def main():
    desi = os.path.join(HERE, "desi_qso.csv")
    sd = sorted(os.path.join(HERE, f) for f in os.listdir(HERE)
                if f.startswith("sdss_qso_") and f.endswith(".csv")
                and f[len("sdss_qso_"):-4].isdigit())
    print("reading", flush=True)
    ra1, de1, z1 = read(desi)
    ra2, de2, z2 = read_many(sd)
    print("DESI %d, SDSS %d" % (len(ra1), len(ra2)), flush=True)

    print("matching", flush=True)
    j = match(ra1, de1, ra2, de2)
    ok = j >= 0
    zd = z1[ok]
    zs = z2[j[ok]]
    print("pairs: %d" % len(zd), flush=True)

    d = np.abs(zd - zs) / (1.0 + zs)
    dis = d > DIS
    print("disagreeing: %d (%.2f%%)" % (dis.sum(), 100 * dis.mean()),
          flush=True)

    bd = flags(zd, DESI_BANDS)
    bs = flags(zs, SDSS_BANDS)
    both = bd & bs
    keep = ~both
    print("thrown away, both in their own band: %d" % both.sum(), flush=True)

    for name, b, other in (("DESI", bd, bs), ("SDSS", bs, bd)):
        sel_in = keep & b & ~other
        sel_out = keep & ~b & ~other
        d_in, n_in, p_in = rate(dis, sel_in)
        d_out, n_out, p_out = rate(dis, sel_out)
        print("\n%s band" % name)
        print("  in  : %7d of %8d disagree (%.3f%%)" % (d_in, n_in,
                                                        100 * p_in))
        print("  out : %7d of %8d disagree (%.3f%%)" % (d_out, n_out,
                                                        100 * p_out))
        print("  excess: %.1f sigma" % sigma(d_in, n_in, p_out))

    # control: bands that are not a join
    rnd = random.Random(20261230)
    got = []
    for _ in range(50):
        c = rnd.uniform(4200.0, 9200.0)
        if any(lo - 300 < c < hi + 300 for lo, hi in DESI_BANDS + SDSS_BANDS):
            continue
        fake = [(c - 135.0, c + 135.0)]
        fb = flags(zd, fake)
        sel_in = keep & fb
        sel_out = keep & ~fb
        d_in, n_in, p_in = rate(dis, sel_in)
        d_out, n_out, p_out = rate(dis, sel_out)
        if n_in < 200 or n_out < 200:
            continue
        got.append((sigma(d_in, n_in, p_out), round(c)))
    got.sort(reverse=True)
    if got:
        print("\ncontrol, %d bands that are not a join: best %.1f sigma "
              "(at %d A), median %.1f" %
              (len(got), got[0][0], got[0][1], got[len(got) // 2][0]))

    np.save(os.path.join(HERE, "pair_z.npy"),
            np.vstack([zd, zs, dis.astype(float), bd.astype(float),
                       bs.astype(float)]))
    print("\nsaved pair_z.npy", flush=True)


if __name__ == "__main__":
    main()
