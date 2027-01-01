"""The colour verdict rule for galaxies, written down in
Sky Hunt/joinz/RULES.md entry 10 at 11:06 ET on 30 Dec 2026, before a
single galaxy was pulled, and not changed since.

Build the locus of g-r and r-i against redshift from the pairs where the
two surveys AGREE. Then, for a pair where they disagree, ask which of the
two redshifts the galaxy's own colours fit. Measure how often that
question is answered wrongly, on galaxies whose redshift is known.
"""
import os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
DIS = 0.01          # what counts as a disagreement
BIN = 0.01          # locus bin width in redshift
NMIN = 20           # a bin with fewer than this cannot score
MARGIN = 3.0        # how much better the winner must be
NEAR = 3.0          # and how close the winner must itself sit
FLOOR = 0.02        # smallest spread allowed, magnitudes
ZMAX = 1.2          # above this the locus has no galaxies to build on


def locus(z, gr, ri):
    """median and spread of the two colours in bins of BIN in redshift,
    plus the sorted members of each bin so one galaxy can be left out."""
    b = np.floor(z / BIN).astype(np.int64)
    out = {}
    order = np.argsort(b, kind="stable")
    bs = b[order]
    uniq, first = np.unique(bs, return_index=True)
    last = np.append(first[1:], len(bs))
    for u, f, l in zip(uniq.tolist(), first.tolist(), last.tolist()):
        idx = order[f:l]
        if len(idx) < NMIN:
            continue
        g = gr[idx]
        r = ri[idx]
        out[u] = (float(np.median(g)),
                  max(float(np.median(np.abs(g - np.median(g)))), FLOOR),
                  float(np.median(r)),
                  max(float(np.median(np.abs(r - np.median(r)))), FLOOR),
                  g, r, idx)
    return out


def score(loc, zcand, gr, ri):
    """how many spreads away the colours sit, or nan if the bin is empty"""
    out = np.full(len(zcand), np.nan)
    b = np.floor(zcand / BIN).astype(np.int64)
    for u in np.unique(b):
        if u not in loc:
            continue
        mg, sg, mr, sr, _, _, _ = loc[int(u)]
        m = b == u
        out[m] = np.abs(gr[m] - mg) / sg + np.abs(ri[m] - mr) / sr
    return out


def main():
    a = np.load(os.path.join(HERE, sys.argv[1] if len(sys.argv) > 1 else "gal_pairs.npy"))
    zd, zs = a[0], a[1]
    zw, typ = a[2], a[3]
    u, g, r, i, zm = a[4], a[5], a[6], a[7], a[8]
    ra, dec = a[9], a[10]
    print("pairs read: %d" % len(zd), flush=True)

    good = ((g > 0) & (g < 40) & (r > 0) & (r < 40) & (i > 0) & (i < 40))
    gr = g - r
    ri = r - i
    good &= np.isfinite(gr) & np.isfinite(ri) & (np.abs(gr) < 5) & (np.abs(ri) < 5)
    print("with usable colours: %d" % int(good.sum()), flush=True)

    d = np.abs(zd - zs) / (1.0 + zs)
    agree = good & (d <= DIS)
    disag = good & (d > DIS)
    print("agreeing %d, disagreeing %d" % (int(agree.sum()), int(disag.sum())),
          flush=True)

    zmid = 0.5 * (zd + zs)
    ok = agree & (zmid < ZMAX)
    loc = locus(zmid[ok], gr[ok], ri[ok])
    print("locus built from %d agreeing galaxies in %d bins of %.2f"
          % (int(ok.sum()), len(loc), BIN), flush=True)

    # --- the verdicts -------------------------------------------------
    jd = np.flatnonzero(disag)
    sd = score(loc, zd[jd], gr[jd], ri[jd])
    ss = score(loc, zs[jd], gr[jd], ri[jd])
    usable = np.isfinite(sd) & np.isfinite(ss)
    print("disagreeing pairs both of whose redshifts the locus covers: %d"
          % int(usable.sum()), flush=True)

    win_d = usable & (ss - sd >= MARGIN) & (sd <= NEAR)
    win_s = usable & (sd - ss >= MARGIN) & (ss <= NEAR)
    print("colours prefer the DESI value: %d" % int(win_d.sum()))
    print("colours prefer the SDSS value: %d" % int(win_s.sum()))
    print("undecided: %d" % int((usable & ~win_d & ~win_s).sum()), flush=True)

    # --- the error rate, measured on galaxies whose redshift is known ---
    rng = np.random.default_rng(20261230)
    pool = np.concatenate([zd[jd][usable], zs[jd][usable]])
    pool = pool[(pool >= 0) & (pool < ZMAX)]
    if len(pool) < 20 or int(usable.sum()) == 0:
        print("\nno error test possible: the locus covers both redshifts of "
              "only %d disagreeing pairs, so there is nothing to draw a "
              "false redshift from. The rule is reported as giving no "
              "verdicts." % int(usable.sum()))
        return
    ja = np.flatnonzero(ok)
    ntest = min(20000, len(ja))
    pick = rng.choice(ja, size=ntest, replace=False)

    ztrue = zmid[pick]
    zfalse = rng.choice(pool, size=ntest)
    bad = np.abs(zfalse - ztrue) / (1.0 + ztrue) <= DIS
    while bad.any():
        zfalse[bad] = rng.choice(pool, size=int(bad.sum()))
        bad = np.abs(zfalse - ztrue) / (1.0 + ztrue) <= DIS

    # leave each test galaxy out of its own bin, as the rule says
    pos = {int(v): k for k, v in enumerate(ja)}       # row -> place in ok
    grp, rip = gr[pick], ri[pick]
    st = np.full(ntest, np.nan)
    bt = np.floor(ztrue / BIN).astype(np.int64)
    for n in range(ntest):
        bb = int(bt[n])
        if bb not in loc:
            continue
        mg, sg, mr, sr, gvals, rvals, idx = loc[bb]
        k = np.flatnonzero(idx == pick[n])
        if len(k):
            gv = np.delete(gvals, k[0])
            rv = np.delete(rvals, k[0])
        else:
            gv, rv = gvals, rvals
        if len(gv) < NMIN - 1:
            continue
        m1 = np.median(gv)
        s1 = max(float(np.median(np.abs(gv - m1))), FLOOR)
        m2 = np.median(rv)
        s2 = max(float(np.median(np.abs(rv - m2))), FLOOR)
        st[n] = abs(grp[n] - m1) / s1 + abs(rip[n] - m2) / s2
    sf = score(loc, zfalse, grp, rip)

    use = np.isfinite(st) & np.isfinite(sf)
    prefer_false = use & (st - sf >= MARGIN) & (sf <= NEAR)
    prefer_true = use & (sf - st >= MARGIN) & (st <= NEAR)
    decided = int(prefer_false.sum() + prefer_true.sum())
    err = prefer_false.sum() / max(decided, 1)
    print("\nerror test on %d galaxies whose redshift both surveys agree on:"
          % int(use.sum()))
    print("  the rule decided %d of them" % decided)
    print("  it preferred the made-up redshift %d times" % int(prefer_false.sum()))
    print("  error rate: %.2f%%  (threshold 5%%)" % (100 * err))
    print("  VERDICT: %s" % ("FAILED, reported as failed" if err > 0.05
                             else "passes, verdicts stand"), flush=True)

    if err <= 0.05:
        keep = win_d | win_s
        rows = np.flatnonzero(keep)
        with open(os.path.join(HERE, "gal_verdicts.csv"), "w",
                  newline="\n") as f:
            f.write("ra,dec,z_desi,z_sdss,score_desi,score_sdss,colours_prefer,"
                    "g_minus_r,r_minus_i,sdss_zwarning,sdss_type\n")
            for n in rows:
                j = jd[n]
                f.write("%.6f,%.6f,%.5f,%.5f,%.2f,%.2f,%s,%.3f,%.3f,%d,%d\n"
                        % (ra[j], dec[j], zd[j], zs[j], sd[n], ss[n],
                           "DESI" if win_d[n] else "SDSS", gr[j], ri[j],
                           int(zw[j]), int(typ[j])))
        print("wrote gal_verdicts.csv: %d rows" % len(rows))


if __name__ == "__main__":
    main()
