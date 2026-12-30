"""Find narrow spikes in a redshift histogram and ask whether they sit
where a template feature lands on a camera join.

Usage: spikes.py hist.csv bincol classcol countcol binwidth glue1,glue2 [class]
Everything is decided by the rules in Sky Hunt/joinz/RULES.md.
"""
import sys, io, csv, math

FEAT = {
    "Lya": 1215.67, "CIV": 1549.5, "CIII]": 1908.7, "MgII": 2799.1,
    "[OII]": 3727.4, "4000break": 3950.0, "Hbeta": 4861.3,
    "[OIII]": 5006.8, "Halpha": 6562.8,
}
# bright night-sky lines, for the throw-away control
SKY = [5577.3, 5889.9, 5895.9, 6300.3, 6363.8, 6863.0, 7341.0, 7913.0,
       8344.0, 8827.0]


def load(path, bw):
    h = {}
    with io.open(path, encoding="utf-8") as f:
        txt = f.read()
    lines = [l for l in txt.split("\n") if l.strip() and not l.startswith("#")]
    rd = csv.DictReader(lines)
    for r in rd:
        try:
            b = int(float(r["b"]))
            n = int(float(r["n"]))
        except (ValueError, KeyError, TypeError):
            continue
        cls = (r.get("class") or r.get("spectype") or "ALL").strip()
        h.setdefault(cls, {})
        h[cls][b] = h[cls].get(b, 0) + n
        h.setdefault("ALL", {})
        h["ALL"][b] = h["ALL"].get(b, 0) + n
    return h


def spikes(hist, bw, zmin, zmax, win=0.03, skip=2, nsig=5.0):
    """A spike is NARROW: one or two bins standing above their own
    neighbourhood. The background is the local median and the noise is the
    local spread (1.4826 x median absolute deviation), never smaller than
    the Poisson noise, so that broad real structure - clusters of galaxies,
    the way targets were picked - raises the background with the bin and
    does not count."""
    w = int(round(win / bw))
    out = []
    bmin, bmax = int(zmin / bw), int(zmax / bw)
    for b in range(bmin, bmax):
        n = hist.get(b, 0)
        if n < 20:
            continue
        side = [hist.get(k, 0) for k in range(b - w, b + w + 1)
                if abs(k - b) > skip]
        side = [v for v in side if v > 0]
        if len(side) < w:
            continue
        s = sorted(side)
        bg = s[len(s) // 2]
        if bg < 5:
            continue
        mad = sorted(abs(v - bg) for v in side)[len(side) // 2] * 1.4826
        noise = max(mad, math.sqrt(bg))
        sig = (n - bg) / noise
        if sig >= nsig:
            out.append((b, (b + 0.5) * bw, n, bg, sig))
    # keep only narrow features: drop any bin that belongs to a run of more
    # than two neighbouring flagged bins
    got = set(b for b, _, _, _, _ in out)
    keep = []
    for rec in out:
        b = rec[0]
        run = 1
        k = b - 1
        while k in got:
            run += 1
            k -= 1
        k = b + 1
        while k in got:
            run += 1
            k += 1
        if run <= 2:
            keep.append(rec)
    return keep


def predict(glues, waves=None):
    waves = waves or FEAT
    p = []
    for g in glues:
        for name, L in waves.items():
            z = g / L - 1.0
            if z > 0.02:
                p.append((z, "%s at %.0f" % (name, g)))
    return sorted(p)


def near(z, preds, tol):
    hits = [p for p in preds if abs(p[0] - z) <= tol]
    return hits


if __name__ == "__main__":
    path = sys.argv[1]
    bw = float(sys.argv[2])
    glues = [float(x) for x in sys.argv[3].split(",")]
    want = sys.argv[4] if len(sys.argv) > 4 else "ALL"
    zmax = float(sys.argv[5]) if len(sys.argv) > 5 else 4.0

    h = load(path, bw)
    print("classes:", {k: sum(v.values()) for k, v in h.items()}, flush=True)
    hist = h[want]
    sp = spikes(hist, bw, 0.05, zmax)
    preds = predict(glues)
    skyp = predict(SKY)
    tol = bw * 1.5

    print("\n%d spikes above 5 sigma in %s, z 0.05 to %.1f" %
          (len(sp), want, zmax))
    nhit = nsky = 0
    for b, z, n, bg, s in sp:
        g = near(z, preds, tol)
        k = near(z, skyp, tol)
        tag = ""
        if g and k:
            tag = "BOTH -> dropped (%s / %s)" % (g[0][1], k[0][1])
        elif g:
            tag = "GLUE %s" % g[0][1]
            nhit += 1
        elif k:
            tag = "sky %s" % k[0][1]
            nsky += 1
        print("  z=%.4f  n=%6d  bg=%6d  %5.1f sigma  %s" %
              (z, n, bg, s, tag))
    print("\nglue hits: %d   sky hits: %d   unexplained: %d" %
          (nhit, nsky, len(sp) - nhit - nsky))

    # chance: how many of a random set of the same size land on a spike
    import random
    random.seed(20261230)
    npred = len([p for p in preds if 0.05 < p[0] < zmax])
    szs = set(int(z / bw) for _, z, _, _, _ in sp)
    cnt = []
    for _ in range(10000):
        c = 0
        for _ in range(npred):
            z = random.uniform(0.05, zmax)
            if any(abs(int(z / bw) - b) <= 1 for b in szs):
                c += 1
        cnt.append(c)
    cnt.sort()
    print("chance: a random set of %d redshifts hits %d spikes on average, "
          "%d at the 99.9 percent point; we hit %d" %
          (npred, sum(cnt) // len(cnt), cnt[int(0.999 * len(cnt))], nhit))
