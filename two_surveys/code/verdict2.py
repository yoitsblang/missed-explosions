"""Extension, decided AFTER seeing the first result and labelled as such.

The first run showed one half of the rule works (a bright resolved object
is almost never a true z>1.5 quasar: 0.08 per cent) and the other half
does not (52 per cent of true low-z quasars look like points). So only
the working half is extended, and only in the way the physics allows:
drop the condition on the LOWER redshift, which the rule never used,
and keep everything else exactly as written.
"""
import io, os, sys, math
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pairs import read, match
from verdict import read_photo, shape, wilson, named


def main():
    HERE = os.path.dirname(os.path.abspath(__file__))
    dra, dde, dz = read(os.path.join(HERE, "desi_qso.csv"))
    P = read_photo()
    sra, sde, sz, sw = P[:, 0], P[:, 1], P[:, 2], P[:, 3]
    ptype, psf_r, mod_r = P[:, 4], P[:, 5], P[:, 6]
    idx = match(dra, dde, sra, sde)
    ok = idx >= 0
    j = idx[ok]
    z1 = dz[ok]
    z2 = sz[j]
    good = (z1 > 0) & (z2 > 0) & (mod_r[j] > 0) & (psf_r[j] > 0) & (mod_r[j] < 30)
    z1, z2, jj = z1[good], z2[good], j[good]
    sh = shape(ptype[jj], psf_r[jj], mod_r[jj])
    mr, zw = mod_r[jj], sw[jj]
    hi = np.maximum(z1, z2)
    lo = np.minimum(z1, z2)
    d = (1 + hi) / (1 + lo) - 1.0

    # one row per SDSS object: keep the worst disagreement
    order = np.argsort(-d)
    seen = set()
    keep = np.zeros(len(d), dtype=bool)
    for t in order.tolist():
        k = int(jj[t])
        if k not in seen:
            seen.add(k)
            keep[t] = True
    print("pairs %d, unique SDSS objects %d" % (len(d), int(keep.sum())), flush=True)

    for zcut in (1.5, 2.0, 3.0):
        ctrl = keep & (d < 0.01) & (lo > zcut) & (mr < 19.5)
        k = int((sh[ctrl] == 1).sum())
        p, l, h = wilson(k, int(ctrl.sum()))
        sel = keep & (d > 0.10) & (hi > zcut) & (sh == 1) & (mr < 19.5)
        print("\nhigher value above %.1f" % zcut, flush=True)
        print("  control, pairs that AGREE up there and are bright: called "
              "resolved %d of %d = %.3f%% [%.3f-%.3f]"
              % (k, int(ctrl.sum()), 100 * p, 100 * l, 100 * h), flush=True)
        print("  disagreeing, bright and resolved -> the HIGHER value is "
              "rejected: %d objects" % int(sel.sum()), flush=True)
        print("  expected by the control's error rate: %.1f"
              % (p * int((keep & (d > 0.10) & (hi > zcut) & (mr < 19.5)).sum())),
              flush=True)
        if zcut == 1.5:
            out = os.path.join(HERE, "rejected_high_z.csv")
            with io.open(out, "w", encoding="utf-8", newline="\n") as f:
                f.write("ra,dec,z_desi,z_sdss,rejected_value,kept_value,"
                        "which_survey_is_wrong,sdss_zwarning,sdss_type,"
                        "psfmag_r,modelmag_r,likely_swapped_lines\n")
                ii = np.where(sel)[0]
                ii = ii[np.argsort(-hi[ii])]
                for t in ii:
                    wrong = "SDSS" if z2[t] > z1[t] else "DESI"
                    f.write("%.6f,%.6f,%.5f,%.5f,%.5f,%.5f,%s,%d,%d,%.3f,%.3f,%s\n"
                            % (sra[jj[t]], sde[jj[t]], z1[t], z2[t], hi[t], lo[t],
                               wrong, int(zw[t]), int(ptype[jj[t]]),
                               psf_r[jj[t]], mr[t],
                               named(float((1 + hi[t]) / (1 + lo[t])))))
            print("  wrote rejected_high_z.csv", flush=True)
            w = np.array(["SDSS" if z2[t] > z1[t] else "DESI"
                          for t in np.where(sel)[0]])
            print("  of those, SDSS holds the rejected value in %d, DESI in %d"
                  % (int((w == "SDSS").sum()), int((w == "DESI").sum())), flush=True)


if __name__ == "__main__":
    main()
