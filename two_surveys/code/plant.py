"""How big a pile-up would we have seen? Plant extra objects into one bin
of a real histogram and raise the number until the finder calls it a spike.
Gives the upper limit that a null result is worth.

Usage: plant.py hist.csv binwidth class zmax
"""
import sys, io
from spikes import load, spikes, predict, FEAT


def limit(hist, bw, b, zmax, nsig=5.0):
    base = dict(hist)
    lo, hi = 1, 100000
    n0 = base.get(b, 0)
    while lo < hi:
        mid = (lo + hi) // 2
        base[b] = n0 + mid
        z = (b + 0.5) * bw
        got = spikes(base, bw, max(0.05, z - 0.01), z + 0.01, nsig=nsig)
        if any(x[0] == b for x in got):
            hi = mid
        else:
            lo = mid + 1
    base[b] = n0
    return lo, n0


if __name__ == "__main__":
    path, bw, want, zmax = sys.argv[1], float(sys.argv[2]), sys.argv[3], \
        float(sys.argv[4])
    glues = [float(x) for x in sys.argv[5].split(",")]
    h = load(path, bw)[want]
    preds = [p for p in predict(glues) if 0.05 < p[0] < zmax]
    tot = sum(h.values())
    print("%s: %d objects, bin width %.3f" % (want, tot, bw))
    print("%-22s %8s %8s %10s %9s" %
          ("predicted redshift", "z", "in bin", "would need", "share"))
    worst = 0.0
    for z, name in preds:
        b = int(z / bw)
        need, n0 = limit(h, bw, b, zmax)
        share = 100.0 * need / tot
        worst = max(worst, share)
        print("%-22s %8.4f %8d %10d %8.4f%%" % (name, z, n0, need, share))
    print("\nA pile-up bigger than %.4f%% of the survey at any one of these "
          "redshifts could not have hidden." % worst)
