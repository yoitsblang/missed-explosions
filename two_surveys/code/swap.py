"""When two surveys give a quasar two different distances, one of them
put the wrong name on a line. That leaves a fingerprint: the ratio
(1 + z_one) / (1 + z_other) is then exactly the ratio of the two lines
that were swapped, the same number every time.

So take the pairs that disagree and look at that ratio. If the mistakes
are line swaps, the ratios pile up on a short list of values that can be
written down in advance from a table of wavelengths.
"""
import os, math, itertools
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
LINES = {"Lyb+OVI": 1033.8, "Lya": 1215.67, "SiIV": 1399.8, "CIV": 1549.5,
         "HeII": 1640.4, "CIII]": 1908.7, "MgII": 2799.1, "[OII]": 3727.4,
         "Hbeta": 4861.3, "[OIII]": 5006.8, "Halpha": 6562.8}
TOL = 0.004          # how close a ratio must sit to count, written first


def main():
    a = np.load(os.path.join(HERE, "pair_z.npy"))
    zd, zs = a[0], a[1]
    dis = a[2] > 0.5
    r = (1.0 + zd[dis]) / (1.0 + zs[dis])
    r = np.where(r < 1.0, 1.0 / r, r)          # always the larger over the smaller
    print("disagreeing pairs: %d" % len(r))

    pairs = []
    for (n1, l1), (n2, l2) in itertools.combinations(LINES.items(), 2):
        hi, lo = (l1, l2) if l1 > l2 else (l2, l1)
        nm = ("%s/%s" % (n1, n2)) if l1 > l2 else ("%s/%s" % (n2, n1))
        pairs.append((hi / lo, nm))
    pairs.sort()

    hit = np.zeros(len(r), dtype=bool)
    rows = []
    for ratio, nm in pairs:
        if ratio > 6:
            continue
        m = np.abs(r / ratio - 1.0) < TOL
        n = int(m.sum())
        if n >= 10:
            rows.append((n, ratio, nm))
        hit |= m
    rows.sort(reverse=True)
    print("\nratios that a line swap would give (within %.1f%%):" % (100 * TOL))
    for n, ratio, nm in rows:
        print("  %-18s ratio %.4f   %5d pairs   %5.1f%% of all "
              "disagreements" % (nm, ratio, n, 100.0 * n / len(r)))

    print("\nexplained by one named swap: %d of %d (%.1f%%)" %
          (hit.sum(), len(r), 100.0 * hit.mean()))

    # control, done the way the claim is made: a whole SET of made-up
    # ratios, the same number of them, and count how many pairs the set
    # catches between them
    nset = len([p for p in pairs if p[0] <= 6])
    rng = np.random.default_rng(20261230)
    tot = []
    for _ in range(500):
        fakes = []
        while len(fakes) < nset:
            f = float(rng.uniform(1.02, 6.0))
            if any(abs(f / p[0] - 1) < 3 * TOL for p in pairs):
                continue
            fakes.append(f)
        m = np.zeros(len(r), dtype=bool)
        for f in fakes:
            m |= np.abs(r / f - 1.0) < TOL
        tot.append(int(m.sum()))
    tot.sort()
    print("control: %d made-up sets of %d ratios catch between them "
          "%d pairs on average, at most %d; the real line list catches %d"
          % (len(tot), nset, tot[len(tot) // 2], tot[-1], int(hit.sum())))

    # how far apart are the two values when they disagree?
    d = np.abs(zd[dis] - zs[dis]) / (1 + zs[dis])
    print("\nsize of the disagreement: median %.3f, "
          "a tenth are above %.3f" % (float(np.median(d)),
                                      float(np.quantile(d, 0.9))))

    # the serious ones only: a small difference can be noise, a big one
    # cannot, and a swapped line always gives a big one
    for cut in (0.05, 0.1, 0.3):
        big = d > cut
        print("  of the %5d pairs that differ by more than %.2f, "
              "%4d (%4.1f%%) sit on a named line swap"
              % (int(big.sum()), cut, int((hit & big).sum()),
                 100.0 * (hit & big).sum() / max(big.sum(), 1)))


if __name__ == "__main__":
    main()

