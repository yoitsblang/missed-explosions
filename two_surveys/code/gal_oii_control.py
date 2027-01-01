"""The attack on the [O II]/H-alpha result: is the colour rule simply biased
towards the higher of two redshifts that sit a factor 1.7608 apart?
Written before the answer was seen."""
import os; os.environ["OPENBLAS_NUM_THREADS"] = "1"
import numpy as np, sys
sys.path.insert(0, ".")
import gal_colour as GC
a = np.load("gal_pairs_clean.npy")
zd, zs, g, r, i = a[0], a[1], a[5], a[6], a[7]
good = (g > 0) & (g < 40) & (r > 0) & (r < 40) & (i > 0) & (i < 40)
gr, ri = g - r, r - i
good &= np.isfinite(gr) & np.isfinite(ri) & (np.abs(gr) < 5) & (np.abs(ri) < 5)
d = np.abs(zd - zs) / (1.0 + zs)
agree = good & (d <= GC.DIS)
zmid = 0.5 * (zd + zs)
ok = agree & (zmid < GC.ZMAX)
loc = GC.locus(zmid[ok], gr[ok], ri[ok])
print("locus from %d agreeing galaxies" % int(ok.sum()), flush=True)
K = 6562.8 / 3727.1          # the [O II] / H-alpha factor
ja = np.flatnonzero(ok)
rng = np.random.default_rng(20270101)
ja = rng.permutation(ja)[:40000]
ztrue = zmid[ja]
for name, zfake in (("fake LOWER  (true line called H-alpha)", (1 + ztrue) / K - 1),
                    ("fake HIGHER (true line called [O II])", (1 + ztrue) * K - 1)):
    st = GC.score(loc, ztrue, gr[ja], ri[ja])
    sf = GC.score(loc, zfake, gr[ja], ri[ja])
    use = np.isfinite(st) & np.isfinite(sf) & (zfake >= 0) & (zfake < GC.ZMAX)
    win_t = use & (sf - st >= GC.MARGIN) & (st <= GC.NEAR)
    win_f = use & (st - sf >= GC.MARGIN) & (sf <= GC.NEAR)
    n = int(use.sum())
    print("%s: judged %5d  right %5d  WRONG %4d  (%.2f %% of those judged)"
          % (name, n, int(win_t.sum()), int(win_f.sum()),
             100.0 * int(win_f.sum()) / max(1, int(win_t.sum()) + int(win_f.sum()))), flush=True)
