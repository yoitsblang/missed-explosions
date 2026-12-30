"""Fill in which of the two DESI rows is the published one.

RULES.md entry 11 asks for the split by primary and non-primary, not by
sort order. SPARCL carries specprimary, exptime and program, so each of
the objects that also has an SDSS spectrum is looked up once.
"""
import os, sys, csv, io
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from spg import post

HERE = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(io.open(os.path.join(HERE, "self_vs_sdss.csv"),
                                   encoding="utf-8")))
out = []
for n, r in enumerate(rows):
    ra, dec = float(r["ra"]), float(r["dec"])
    d = 0.0005
    try:
        res = post("find", {"limit": 20, "sort": "sparcl_id"},
                   {"outfields": ["ra", "dec", "redshift", "specprimary",
                                  "exptime", "program", "redshift_warning"],
                    "search": [["data_release", "DESI-DR1"],
                               ["ra", ra - d, ra + d],
                               ["dec", dec - d, dec + d]]}, 120)
    except Exception as e:
        print(n, "ERR", e, flush=True)
        continue
    recs = [x for x in res if "ra" in x and x.get("redshift_warning") == 0]
    prim = [x for x in recs if x.get("specprimary")]
    nonp = [x for x in recs if not x.get("specprimary")]
    if not prim or not nonp:
        print(n, "skip: %d primary, %d other" % (len(prim), len(nonp)), flush=True)
        continue
    zp = float(prim[0]["redshift"])
    zn = float(nonp[0]["redshift"])
    zsd = float(r["z_sdss"])
    dp = abs(zp - zsd) / (1 + zsd)
    dn = abs(zn - zsd) / (1 + zsd)
    out.append(dict(ra=ra, dec=dec, z_primary=zp, z_other=zn, z_sdss=zsd,
                    exp_primary=prim[0].get("exptime"),
                    exp_other=nonp[0].get("exptime"),
                    prog_primary=prim[0].get("program"),
                    prog_other=nonp[0].get("program"),
                    nearer="primary" if dp < dn else "other"))
    print(n, out[-1]["nearer"], "%.4f vs %.4f  sdss %.4f" % (zp, zn, zsd),
          flush=True)

w = [x for x in out if x["nearer"] == "primary"]
print("\nSDSS is nearer the PUBLISHED (primary) value: %d of %d"
      % (len(w), len(out)))
print("SDSS is nearer the other observation:         %d of %d"
      % (len(out) - len(w), len(out)))
if out:
    with io.open(os.path.join(HERE, "self_primary.csv"), "w",
                 encoding="utf-8", newline="\n") as f:
        wr = csv.DictWriter(f, list(out[0]))
        wr.writeheader()
        wr.writerows(out)
    print("wrote self_primary.csv")
