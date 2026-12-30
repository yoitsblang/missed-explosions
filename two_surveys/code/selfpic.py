"""Entry 12: turn the validated picture rule on the self-disagreements.

The rule, its thresholds, the window and the error rate are all fixed in
Sky Hunt/joinz/RULES.md entry 9 and entry 12 with its 12:40 correction,
written before any imaging for these objects was read. The rule never
sees a redshift ordering or a survey name; it sees type, psfMag_r and
modelMag_r.
"""
import io, os, sys, csv
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pairs import match
from verdict import read_photo, shape, wilson

HERE = os.path.dirname(os.path.abspath(__file__))


def load(fn):
    rows = list(csv.DictReader(io.open(os.path.join(HERE, fn), encoding="utf-8")))
    k = list(rows[0].keys())
    ra = np.array([float(r[k[0]]) for r in rows])
    de = np.array([float(r[k[1]]) for r in rows])
    za = np.array([float(r[k[2]]) for r in rows])
    zb = np.array([float(r[k[3]]) for r in rows])
    nm = [r[k[6]] for r in rows]
    return ra, de, za, zb, nm


def run(tag, fn, P):
    ra, de, za, zb, nm = load(fn)
    sra, sde = P[:, 0], P[:, 1]
    ptype, psf_r, mod_r = P[:, 4], P[:, 5], P[:, 6]
    hi, lo = np.maximum(za, zb), np.minimum(za, zb)
    win = (hi > 1.5) & (lo < 0.5)
    print("\n=== %s: %d self-disagreeing objects ===" % (tag, len(ra)))
    print("  inside the validated window (one > 1.5, one < 0.5): %d"
          % int(win.sum()))
    print("  outside it, out of scope: %d" % int((~win).sum()))
    if win.sum() == 0:
        return []
    idx = match(ra[win], de[win], sra, sde)
    ok = idx >= 0
    print("  of those, with SDSS imaging alone inside 3 arcsec: %d"
          % int(ok.sum()))
    j = idx[ok]
    use = (mod_r[j] > 0) & (psf_r[j] > 0) & (mod_r[j] < 30)
    j = j[use]
    sel = np.where(win)[0][ok][use]
    sh = shape(ptype[j], psf_r[j], mod_r[j])
    decided = (sh == 1) & (mod_r[j] < 19.5)
    print("  usable imaging: %d; resolved and brighter than 19.5: %d"
          % (len(j), int(decided.sum())))
    out = []
    for t in np.where(decided)[0]:
        i = sel[t]
        out.append(dict(survey=tag, ra=ra[i], dec=de[i],
                        z_a=za[i], z_b=zb[i],
                        right=float(min(za[i], zb[i])),
                        wrong=float(max(za[i], zb[i])),
                        swap=nm[i], model_r=float(mod_r[j[t]]),
                        psf_minus_model=float(psf_r[j[t]] - mod_r[j[t]])))
    for r in out:
        print("    %10.6f %+10.6f  %.4f vs %.4f  far one wrong  r=%.2f  %s"
              % (r["ra"], r["dec"], r["z_a"], r["z_b"], r["model_r"],
                 r["swap"] or "-"))
    return out


def main():
    P = read_photo()
    print("SDSS quasar spectra with imaging: %d" % len(P), flush=True)
    rows = run("SDSS", "sdss_self_disagree.csv", P)
    rows += run("DESI", "self_disagree.csv", P)
    print("\ndecided in both surveys together: %d" % len(rows))
    if len(rows) < 5:
        print("FEWER THAN 5: entry 12 says this is reported as "
              "'too few to say', with the count. No claim is made.")
    sw = [r["swap"] for r in rows if r["swap"]]
    print("on a named swap: %d of %d; distinct pairs: %s"
          % (len(sw), len(rows), sorted(set(sw))))
    out = os.path.join(HERE, "self_decided.csv")
    with io.open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write("survey,ra,dec,z_a,z_b,right,wrong,swap,model_r,psf_minus_model\n")
        for r in rows:
            f.write("%s,%.6f,%.6f,%.5f,%.5f,%.5f,%.5f,%s,%.3f,%.3f\n"
                    % (r["survey"], r["ra"], r["dec"], r["z_a"], r["z_b"],
                       r["right"], r["wrong"], r["swap"], r["model_r"],
                       r["psf_minus_model"]))
    print("wrote", out)


if __name__ == "__main__":
    main()
