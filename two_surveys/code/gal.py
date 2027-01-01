"""The same crossed test on galaxies, pre-registered in
Sky Hunt/joinz/RULES.md entry 10 before a single galaxy was pulled.

Galaxies are not quasars: their strong features are a different list,
they are mostly nearby, and most of them are resolved in the imaging.
The question is the same one. When two surveys give the same galaxy two
different distances, do the disagreements pile up on the ratios that a
swapped line name would give?
"""
import io, os, sys, math, itertools
import numpy as np

import pairs as P

HERE = os.path.dirname(os.path.abspath(__file__))

# written down before the galaxies were pulled: RULES.md entry 10
GAL = {"[OII]": 3727.4, "CaK": 3933.7, "break4000": 3950.0, "CaH": 3968.5,
       "Hdelta": 4101.7, "Hgamma": 4340.5, "Hbeta": 4861.3,
       "[OIII]a": 4958.9, "[OIII]b": 5006.8, "Mgb": 5175.0, "NaD": 5892.9,
       "Halpha": 6562.8, "[NII]": 6583.5, "[SII]": 6716.4}
TOL = 0.004
DIS = 0.01


def read_sdss(path):
    """ra, dec, z, zWarning, type, u, g, r, i, zmag"""
    skip = 0
    with io.open(path, encoding="utf-8") as f:
        for i, line in enumerate(f):
            if line.lower().startswith("ra,"):
                skip = i + 1
                break
            if i > 5:
                break
    return np.loadtxt(path, delimiter=",", skiprows=skip,
                      usecols=tuple(range(10)))


def main():
    print("reading DESI", flush=True)
    ra1, de1, z1 = P.read(os.path.join(HERE, (sys.argv[1] if len(sys.argv) > 1 else "desi_galaxy.csv")))
    print("  %d DESI galaxies" % len(ra1), flush=True)

    tags = sorted(f for f in os.listdir(HERE)
                  if f.startswith("sdss_gal_") and f.endswith(".csv")
                  and f != "sdss_gal_inst.csv")
    blocks = []
    for t in tags:
        b = read_sdss(os.path.join(HERE, t))
        print("  %-20s %7d" % (t, len(b)), flush=True)
        blocks.append(b)
    S = np.vstack(blocks)
    print("  %d SDSS galaxy spectra" % len(S), flush=True)
    ra2, de2, z2 = S[:, 0], S[:, 1], S[:, 2]

    print("matching (1 arcsec, alone inside 3 arcsec, both sides)", flush=True)
    j = P.match(ra1, de1, ra2, de2)
    ok = j >= 0
    k = j[ok]
    zd, zs = z1[ok], z2[k]
    print("pairs: %d" % len(zd), flush=True)

    d = np.abs(zd - zs) / (1.0 + zs)
    for cut in (0.01, 0.10, 0.30):
        print("  differ by more than %4.0f%%: %6d (%.3f%%)"
              % (100 * cut, int((d > cut).sum()), 100 * (d > cut).mean()))

    np.save(os.path.join(HERE, (sys.argv[2] if len(sys.argv) > 2 else "gal_pairs.npy")),
            np.vstack([zd, zs, S[k, 3], S[k, 4], S[k, 5], S[k, 6],
                       S[k, 7], S[k, 8], S[k, 9], ra1[ok], de1[ok]]))
    print("saved gal_pairs.npy", flush=True)

    # the fingerprint, exactly as for the quasars
    dis = d > DIS
    r = (1.0 + zd[dis]) / (1.0 + zs[dis])
    r = np.where(r < 1.0, 1.0 / r, r)

    plist = []
    for (n1, l1), (n2, l2) in itertools.combinations(GAL.items(), 2):
        hi, lo = (l1, l2) if l1 > l2 else (l2, l1)
        nm = ("%s/%s" % (n1, n2)) if l1 > l2 else ("%s/%s" % (n2, n1))
        q = hi / lo
        if 1.0 < q <= 6.0:
            plist.append((q, nm))
    plist.sort()
    print("\n%d usable ratios from %d lines" % (len(plist), len(GAL)))

    # Galaxy lines are crowded, so several different swaps give ratios
    # that sit inside the tolerance of each other and cannot be told
    # apart. Group those and report the group, not four separate rows
    # counting the same pairs. This changes how the answer is written
    # down, not what is counted: the union below is unchanged.
    groups = []
    for q, nm in plist:
        if groups and abs(q / groups[-1][0][-1] - 1.0) < 2 * TOL:
            groups[-1][0].append(q)
            groups[-1][1].append(nm)
        else:
            groups.append(([q], [nm]))
    import math as _m
    _iv = sorted((_m.log(q) - TOL, _m.log(q) + TOL) for q, _ in plist)
    _mg = []
    for _a, _b in _iv:
        if _mg and _a <= _mg[-1][1]:
            _mg[-1][1] = max(_mg[-1][1], _b)
        else:
            _mg.append([_a, _b])
    _span = _m.log(plist[-1][0]) - _m.log(plist[0][0])
    COVER = 100.0 * sum(b - a for a, b in _mg) / _span
    print("%d of them fall into %d groups that cannot be told apart"
          % (len(plist), len(groups)))
    print("they cover %.1f%% of the span they occupy, so that share of all "
          "ratios would land on one by chance (the quasar list covers 23.6%%)"
          % COVER)

    hit = np.zeros(len(r), dtype=bool)
    rows = []
    for qs, nms in groups:
        m = np.zeros(len(r), dtype=bool)
        for q in qs:
            m |= np.abs(r / q - 1.0) < TOL
        n = int(m.sum())
        if n >= 10:
            rows.append((n, sum(qs) / len(qs), nms))
        hit |= m
    rows.sort(key=lambda x: -x[0])
    print("\nratios a line swap would give (within %.1f%%), "
          "one row per group:" % (100 * TOL))
    for n, q, nms in rows[:12]:
        lab = nms[0] if len(nms) == 1 else "%s (or %d like it)" % (nms[0],
                                                                   len(nms) - 1)
        print("  %-34s ratio %.4f  %6d pairs  %5.1f%%"
              % (lab, q, n, 100.0 * n / len(r)))
    print("\nexplained by one named swap: %d of %d (%.1f%%)  "
          "-- against %.1f%% expected from the crowding alone"
          % (hit.sum(), len(r), 100.0 * hit.mean(), COVER))

    # the set-level control, same rule as the quasar page: a fake that
    # lands within 3*TOL of a real ratio is thrown away
    # "the same range" of RULES.md entry 10 means the range the galaxy
    # ratios actually occupy. They all lie between about 1.0 and 1.8,
    # because the galaxy lines are packed into one short stretch of
    # wavelength. Drawing fakes up to 6.0, as the quasar run does, would
    # scatter them where no real ratio can sit and make the control far
    # too easy. The draw is therefore over the real list's own span.
    lo_q = min(q for q, _ in plist)
    hi_q = max(q for q, _ in plist)
    print("\ncontrol drawn over the span the real ratios occupy: "
          "%.3f to %.3f" % (lo_q, hi_q))
    rng = np.random.default_rng(20261230)
    tot = []
    short = 0
    qs_only = np.array([q for q, _ in plist])
    for _ in range(500):
        fakes = []
        tries = 0
        while len(fakes) < len(plist) and tries < 400 * len(plist):
            tries += 1
            f = float(rng.uniform(lo_q, hi_q))
            if np.any(np.abs(f / qs_only - 1.0) < 3 * TOL):
                continue
            fakes.append(f)
        if len(fakes) < len(plist):
            short += 1
        m = np.zeros(len(r), dtype=bool)
        for f in fakes:
            m |= np.abs(r / f - 1.0) < TOL
        tot.append(int(m.sum()))
    tot.sort()
    if short:
        print("WARNING: %d of 500 made-up sets could not be filled to %d "
              "ratios, because the real list leaves too little free room. "
              "Those sets are smaller than the real one, which makes the "
              "control EASIER to beat, so the comparison below is not a "
              "fair one and is reported as such." % (short, len(plist)))
    print("control: 500 made-up sets of %d ratios catch a median of %d "
          "pairs, at most %d; the real list catches %d  (beaten %d of 500)"
          % (len(plist), tot[250], tot[-1], int(hit.sum()),
             sum(1 for t in tot if t >= hit.sum())))

    # which survey gives the larger value, and the serious ones only
    bigger_d = int((zd[dis] > zs[dis]).sum())
    print("\nDESI gives the larger value in %d of %d (%.0f%%)"
          % (bigger_d, int(dis.sum()), 100.0 * bigger_d / max(dis.sum(), 1)))
    dd = d[dis]
    for cut in (0.10, 0.30):
        big = dd > cut
        print("  of the %5d pairs that differ by more than %.2f, %4d "
              "(%4.1f%%) sit on a named swap"
              % (int(big.sum()), cut, int((hit & big).sum()),
                 100.0 * (hit & big).sum() / max(big.sum(), 1)))
    np.save(os.path.join(HERE, "gal_hit.npy"),
            np.vstack([np.flatnonzero(dis).astype(float), hit.astype(float)]))


if __name__ == "__main__":
    main()
