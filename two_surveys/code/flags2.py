"""Controls and breakdown for the flag test. Same chance control as the
main page: 500 made-up sets of 54 ratios, run separately inside the
clean half and the flagged half."""
import os, sys, math, random
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from swap import LINES as FEAT

HERE = os.path.dirname(os.path.abspath(__file__))
TOL = 0.004
NAMES = sorted(FEAT)
TRUE = []
for i in range(len(NAMES)):
    for j in range(len(NAMES)):
        if i != j:
            TRUE.append((FEAT[NAMES[i]] / FEAT[NAMES[j]], NAMES[i] + " as " + NAMES[j]))
TRUE = [t for t in TRUE if 1.0 < t[0] <= 6.0]   # same list the page uses: 54 ratios


def hits(rat, pairs):
    n = 0
    for r in rat:
        for q, _ in pairs:
            if abs(r - q) < TOL * q:
                n += 1
                break
    return n


def named(rat):
    out = {}
    for r in rat:
        best = None
        for q, nm in TRUE:
            if abs(r - q) < TOL * q and (best is None or abs(r - q) < best[0]):
                best = (abs(r - q), nm)
        if best:
            out[best[1]] = out.get(best[1], 0) + 1
    return out


def main():
    a = np.load(os.path.join(HERE, "flag_pairs.npy"))
    z1, z2, w2 = a[0], a[1], a[2]
    rat = (1.0 + np.maximum(z1, z2)) / (1.0 + np.minimum(z1, z2))
    d = rat - 1.0
    clean = (w2 == 0)
    lo = min(q for q, _ in TRUE)
    hi = max(q for q, _ in TRUE)
    rng = random.Random(20261230)

    for label, m in (("clean", clean), ("flagged", ~clean)):
        sel = m & (d > 0.10)
        r = rat[sel]
        real = hits(r, TRUE)
        fakes = []
        for _ in range(500):
            fake = []
            while len(fake) < len(TRUE):
                f = rng.uniform(lo, hi)
                # a made-up ratio that IS a line ratio is not made up
                if any(abs(f / q - 1.0) < 3 * TOL for q, _ in TRUE):
                    continue
                fake.append((f, ""))
            fakes.append(hits(r, fake))
        fakes.sort()
        beat = sum(1 for f in fakes if f >= real)
        print("%-8s n=%d real=%d  made-up: mean %.1f, max %d, beaten by %d/500"
              % (label, int(sel.sum()), real, sum(fakes) / 500.0, fakes[-1], beat), flush=True)
        nm = named(r)
        tops = sorted(nm.items(), key=lambda kv: -kv[1])[:8]
        print("   top: " + ", ".join("%s %d" % (k, v) for k, v in tops), flush=True)
        # which survey reads higher, per the biggest swaps
        hi_desi = int((z1[sel] > z2[sel]).sum())
        print("   DESI gives the larger distance in %d of %d (%.0f%%)"
              % (hi_desi, int(sel.sum()), 100.0 * hi_desi / max(1, int(sel.sum()))), flush=True)


if __name__ == "__main__":
    main()
