"""SDSS gives two redshifts for the same spectrum: the best fit over all
templates (z) and the best fit with quasar templates left out (z_noqso).
For an object the pipeline calls a galaxy they should agree. Where they
disagree the fit was ambiguous, and the catalogue hands out whichever one
the pipeline happened to prefer.

Question: do those ambiguous fits cluster at the redshifts where a
template feature falls inside the spectrograph's dichroic overlap?

Both numbers come from the same spectrum, so the sky, the weather and the
way the target was picked are identical for the two. That is what makes
this a fair test: anything astrophysical affects both equally and cannot
make them disagree.
"""
import io, csv, math, sys, random

FEAT = {"Lya": 1215.67, "CIV": 1549.5, "CIII]": 1908.7, "MgII": 2799.1,
        "[OII]": 3727.4, "4000break": 3950.0, "Hbeta": 4861.3,
        "[OIII]": 5006.8, "Halpha": 6562.8}
# dichroic overlaps, angstrom
OVER = {"BOSS": (5650.0, 6350.0), "SDSS": (5800.0, 6150.0)}
BW = 0.01


def load(path):
    txt = io.open(path, encoding="utf-8").read()
    lines = [l for l in txt.split("\n") if l.strip() and not l.startswith("#")]
    out = {}
    for r in csv.DictReader(lines):
        try:
            b = int(float(r["b"]))
            n = int(float(r["n"]))
            nd = int(float(r["ndis"]))
        except (ValueError, TypeError, KeyError):
            continue
        key = (r["class"].strip(), r["instrument"].strip())
        out.setdefault(key, {})[b] = (nd, n)
    return out


def inband(z, lo, hi):
    """Is any template feature inside the overlap at this redshift?"""
    for name, L in FEAT.items():
        w = L * (1 + z)
        if lo <= w <= hi:
            return name
    return None


def run(h, cls, inst, zmax=1.5):
    lo, hi = OVER[inst]
    bins = h.get((cls, inst), {})
    inb = [0, 0]
    out = [0, 0]
    for b, (nd, n) in bins.items():
        z = (b + 0.5) * BW
        if not (0.02 < z < zmax):
            continue
        t = inb if inband(z, lo, hi) else out
        t[0] += nd
        t[1] += n
    if out[1] == 0 or inb[1] == 0:
        return None
    pin = inb[0] / inb[1]
    pout = out[0] / out[1]
    # binomial significance of the inside sample against the outside rate
    exp = pout * inb[1]
    sig = (inb[0] - exp) / math.sqrt(max(exp * (1 - pout), 1e-9))
    return dict(cls=cls, inst=inst, n_in=inb[1], d_in=inb[0], p_in=pin,
                n_out=out[1], d_out=out[0], p_out=pout, sigma=sig)


def shifted(h, cls, inst, zmax=1.5, trials=50, seed=20261230):
    """Control: slide the overlap band to wavelengths that are not a
    dichroic and see how often a shifted band looks as strong."""
    rnd = random.Random(seed)
    lo, hi = OVER[inst]
    width = hi - lo
    real = run(h, cls, inst, zmax)
    if real is None:
        return None, []
    got = []
    for _ in range(trials):
        c = rnd.uniform(4200.0, 9000.0)
        if abs(c - (lo + hi) / 2) < width:
            continue
        a, b2 = c - width / 2, c + width / 2
        bins = h.get((cls, inst), {})
        inb = [0, 0]
        out = [0, 0]
        for bb, (nd, n) in bins.items():
            z = (bb + 0.5) * BW
            if not (0.02 < z < zmax):
                continue
            t = inb if inband(z, a, b2) else out
            t[0] += nd
            t[1] += n
        if inb[1] < 50 or out[1] < 50:
            continue
        pout = out[0] / out[1]
        exp = pout * inb[1]
        got.append(((inb[0] - exp) / math.sqrt(max(exp * (1 - pout), 1e-9)),
                    round(c)))
    got.sort(reverse=True)
    return real, got


if __name__ == "__main__":
    h = load(sys.argv[1] if len(sys.argv) > 1 else "noqso.csv")
    print("samples:", {k: sum(v[1] for v in d.values())
                       for k, d in sorted(h.items())})
    for cls in ("GALAXY", "QSO", "STAR"):
        for inst in ("BOSS", "SDSS"):
            r, ctrl = shifted(h, cls, inst)
            if r is None:
                continue
            print("\n%s / %s" % (cls, inst))
            print("  inside the dichroic band:  %7d of %8d disagree "
                  "(%.3f%%)" % (r["d_in"], r["n_in"], 100 * r["p_in"]))
            print("  outside it:                %7d of %8d disagree "
                  "(%.3f%%)" % (r["d_out"], r["n_out"], 100 * r["p_out"]))
            print("  excess inside: %.1f sigma" % r["sigma"])
            if ctrl:
                print("  control, %d bands that are NOT a dichroic: "
                      "best %.1f sigma (at %d A), median %.1f" %
                      (len(ctrl), ctrl[0][0], ctrl[0][1],
                       ctrl[len(ctrl) // 2][0]))
