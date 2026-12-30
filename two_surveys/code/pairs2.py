"""Second pass on the crossed test, with the controls built to mirror the
real procedure step for step.

The first pass compared the real seam bands against sliding bands, but the
sliding version skipped the "throw away pairs that are in both bands"
step, so the two were not the same measurement. Here every control run
goes through exactly the same code as the real one, with only the band
wavelengths changed. It also breaks the excess down by which template
feature lands on the seam, and asks the non-circular question: among the
pairs that disagree, is the value sitting on its own instrument's seam
more often the odd one out than chance allows?
"""
import io, os, math, random
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
FEAT = [("Lya", 1215.67), ("CIV", 1549.5), ("CIII]", 1908.7),
        ("MgII", 2799.1), ("[OII]", 3727.4), ("4000break", 3950.0),
        ("Hbeta", 4861.3), ("[OIII]", 5006.8), ("Halpha", 6562.8)]
DESI_BANDS = [(5660.0, 5930.0), (7420.0, 7720.0)]
SDSS_BANDS = [(5650.0, 6350.0)]
DIS = 0.01


def inband_vec(z, bands):
    """True where any template feature falls in any of the bands."""
    out = np.zeros(len(z), dtype=bool)
    for lo, hi in bands:
        for _, L in FEAT:
            w = L * (1.0 + z)
            out |= (w >= lo) & (w <= hi)
    return out


def which_feature(z, bands):
    name = np.array([""] * len(z), dtype=object)
    for lo, hi in bands:
        for nm, L in FEAT:
            w = L * (1.0 + z)
            m = (w >= lo) & (w <= hi) & (name == "")
            name[m] = "%s at %d-%d" % (nm, lo, hi)
    return name


def one_run(zd, zs, dis, dbands, sbands):
    bd = inband_vec(zd, dbands)
    bs = inband_vec(zs, sbands)
    keep = ~(bd & bs)
    out = keep & ~bd & ~bs
    n_out = int(out.sum())
    if n_out < 500:
        return None
    p_out = float(dis[out].sum()) / n_out
    res = {}
    for nm, b, other in (("DESI", bd, bs), ("SDSS", bs, bd)):
        sel = keep & b & ~other
        n = int(sel.sum())
        if n < 200:
            res[nm] = None
            continue
        d = int(dis[sel].sum())
        exp = p_out * n
        sig = (d - exp) / math.sqrt(max(exp * (1 - p_out), 1e-9))
        res[nm] = (d, n, d / n, sig)
    res["out"] = (int(dis[out].sum()), n_out, p_out)
    return res


def main():
    a = np.load(os.path.join(HERE, "pair_z.npy"))
    zd, zs, dis = a[0], a[1], a[2] > 0.5
    print("pairs %d, disagreeing %d (%.3f%%)" %
          (len(zd), dis.sum(), 100 * dis.mean()), flush=True)

    real = one_run(zd, zs, dis, DESI_BANDS, SDSS_BANDS)
    print("\nREAL seams")
    print("  neither band: %d of %d disagree (%.3f%%)" %
          (real["out"][0], real["out"][1], 100 * real["out"][2]))
    for nm in ("DESI", "SDSS"):
        d, n, p, s = real[nm]
        print("  %s seam only: %d of %d disagree (%.3f%%)  %+.1f sigma" %
              (nm, d, n, 100 * p, s))

    # controls that mirror the procedure exactly
    rnd = random.Random(20261230)
    dwid = [hi - lo for lo, hi in DESI_BANDS]
    swid = [hi - lo for lo, hi in SDSS_BANDS]
    keepd, keeps = [], []
    tries = 0
    while len(keepd) < 200 and tries < 4000:
        tries += 1
        cs = [rnd.uniform(4300.0, 9100.0) for _ in dwid]
        db = [(c - w / 2, c + w / 2) for c, w in zip(cs, dwid)]
        c2 = rnd.uniform(4300.0, 9100.0)
        sb = [(c2 - swid[0] / 2, c2 + swid[0] / 2)]
        bad = any(abs(c - (lo + hi) / 2) < 250
                  for c in cs + [c2]
                  for lo, hi in DESI_BANDS + SDSS_BANDS)
        if bad:
            continue
        r = one_run(zd, zs, dis, db, sb)
        if not r or r["DESI"] is None or r["SDSS"] is None:
            continue
        keepd.append(r["DESI"][3])
        keeps.append(r["SDSS"][3])

    for nm, arr, got in (("DESI", keepd, real["DESI"][3]),
                         ("SDSS", keeps, real["SDSS"][3])):
        arr = sorted(arr)
        if not arr:
            continue
        beat = sum(1 for v in arr if v >= got)
        print("\n%s: %d mirrored control bands, median %+.1f sigma, "
              "best %+.1f, 99th %+.1f" %
              (nm, len(arr), arr[len(arr) // 2], arr[-1],
               arr[int(0.99 * (len(arr) - 1))]))
        print("  the real seam is beaten by %d of %d controls "
              "(p = %.3f)" % (beat, len(arr), (beat + 1) / (len(arr) + 1)))

    # which feature carries it
    print("\nBy feature, DESI seams:")
    bd = inband_vec(zd, DESI_BANDS)
    bs = inband_vec(zs, SDSS_BANDS)
    keep = ~(bd & bs)
    p_out = real["out"][2]
    nmd = which_feature(zd, DESI_BANDS)
    for nm in sorted(set(nmd[bd & keep & ~bs])):
        sel = keep & bd & ~bs & (nmd == nm)
        n = int(sel.sum())
        if n < 100:
            continue
        d = int(dis[sel].sum())
        exp = p_out * n
        print("  %-22s %6d pairs, %4d disagree (%.3f%%)  %+.1f sigma" %
              (nm, n, d, 100 * d / n, (d - exp) /
               math.sqrt(max(exp * (1 - p_out), 1e-9))))

    print("\nBy feature, SDSS seam:")
    nms = which_feature(zs, SDSS_BANDS)
    for nm in sorted(set(nms[bs & keep & ~bd])):
        sel = keep & bs & ~bd & (nms == nm)
        n = int(sel.sum())
        if n < 100:
            continue
        d = int(dis[sel].sum())
        exp = p_out * n
        print("  %-22s %6d pairs, %4d disagree (%.3f%%)  %+.1f sigma" %
              (nm, n, d, 100 * d / n, (d - exp) /
               math.sqrt(max(exp * (1 - p_out), 1e-9))))


main()
