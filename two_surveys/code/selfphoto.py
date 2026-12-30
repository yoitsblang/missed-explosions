"""Entry 12, done as written: PhotoObj by position for the window objects.

The earlier run matched against the SDSS quasar-spectrum file, which only
holds objects that have an SDSS quasar spectrum, so DESI positions were
under-sampled. This asks PhotoObj directly, as entry 12 says, and keeps
every primary photometric object within 3 arcseconds so the "alone
inside 3" test is real.
"""
import io, os, sys, csv, math, time
import urllib.request, urllib.parse
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://skyserver.sdss.org/dr18/SkyServerWS/SearchTools/SqlSearch"


def ask(sql, tries=8):
    q = urllib.parse.urlencode({"cmd": sql, "format": "csv"})
    for k in range(tries):
        try:
            with urllib.request.urlopen(URL + "?" + q, timeout=600) as r:
                return r.read().decode("utf-8", "replace")
        except Exception as e:
            print("retry %d: %s" % (k + 1, e), flush=True)
            time.sleep(20)
    raise SystemExit("gave up")


def load(fn):
    rows = list(csv.DictReader(io.open(os.path.join(HERE, fn), encoding="utf-8")))
    k = list(rows[0].keys())
    out = []
    for r in rows:
        za, zb = float(r[k[2]]), float(r[k[3]])
        if max(za, zb) > 1.5 and min(za, zb) < 0.5:
            out.append((float(r[k[0]]), float(r[k[1]]), za, zb, r[k[6]]))
    return out


def main():
    want = [("SDSS",) + t for t in load("sdss_self_disagree.csv")]
    want += [("DESI",) + t for t in load("self_disagree.csv")]
    print("window objects: %d" % len(want), flush=True)
    conds = []
    for _, ra, de, _, _, _ in want:
        dd = 3.0 / 3600.0
        dr = dd / max(math.cos(math.radians(de)), 0.01)
        conds.append("(ra between %.7f and %.7f and dec between %.7f and %.7f)"
                     % (ra - dr, ra + dr, de - dd, de + dd))
    sql = ("SELECT objID, ra, dec, type, psfMag_r, modelMag_r FROM PhotoObj "
           "WHERE mode = 1 AND (" + " OR ".join(conds) + ")")
    print("query length %d characters" % len(sql), flush=True)
    txt = ask(sql)
    rows = [l for l in txt.splitlines() if l and not l.startswith("#")]
    print("PhotoObj rows returned: %d" % (len(rows) - 1), flush=True)
    rec = list(csv.DictReader(rows))
    pra = np.array([float(r["ra"]) for r in rec])
    pde = np.array([float(r["dec"]) for r in rec])
    pt = np.array([float(r["type"]) for r in rec])
    pp = np.array([float(r["psfMag_r"]) for r in rec])
    pm = np.array([float(r["modelMag_r"]) for r in rec])

    out = []
    stats = dict(none=0, crowded=0, bad=0, point=0, faint=0, decided=0)
    for tag, ra, de, za, zb, nm in want:
        cw = math.cos(math.radians(de))
        d = np.hypot((pra - ra) * cw, pde - de) * 3600.0
        near = np.where(d <= 3.0)[0]
        if len(near) == 0:
            stats["none"] += 1
            continue
        if len(near) > 1:
            stats["crowded"] += 1
            continue
        i = near[0]
        if d[i] > 1.0:
            stats["none"] += 1
            continue
        if not (0 < pm[i] < 30 and 0 < pp[i] < 30):
            stats["bad"] += 1
            continue
        if not (pt[i] == 3 and pp[i] - pm[i] > 0.3):
            stats["point"] += 1
            continue
        if not pm[i] < 19.5:
            stats["faint"] += 1
            continue
        stats["decided"] += 1
        out.append((tag, ra, de, za, zb, min(za, zb), max(za, zb), nm,
                    pm[i], pp[i] - pm[i]))
    print("\nno primary object inside 1 arcsec: %d" % stats["none"])
    print("more than one object inside 3 arcsec, skipped: %d" % stats["crowded"])
    print("unusable magnitudes: %d" % stats["bad"])
    print("not resolved by the rule: %d" % stats["point"])
    print("resolved but fainter than 19.5: %d" % stats["faint"])
    print("DECIDED: %d" % stats["decided"])
    for r in out:
        print("  %-5s %10.6f %+10.6f  %.4f vs %.4f  far one wrong  r=%.2f  %s"
              % (r[0], r[1], r[2], r[3], r[4], r[8], r[7] or "-"))
    with io.open(os.path.join(HERE, "self_decided.csv"), "w",
                 encoding="utf-8", newline="\n") as f:
        f.write("survey,ra,dec,z_a,z_b,right,wrong,swap,model_r,psf_minus_model\n")
        for r in out:
            f.write("%s,%.6f,%.6f,%.5f,%.5f,%.5f,%.5f,%s,%.3f,%.3f\n"
                    % (r[0], r[1], r[2], r[3], r[4], r[5], r[6], r[7], r[8], r[9]))
    print("wrote self_decided.csv")


if __name__ == "__main__":
    main()
