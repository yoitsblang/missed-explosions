"""Dr Juneau's point, tested: re-ask the 41 double-primary positions with
data_release pinned to DESI-DR1, which selfmeta.py did not do."""
import io, os, sys, csv
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import spg
HERE = os.path.dirname(os.path.abspath(__file__))
D = 0.0005
pos = []
for r in csv.DictReader(io.open(os.path.join(HERE, "double_primary.csv"),
                                encoding="utf-8")):
    t = (float(r["ra"]), float(r["dec"]))
    if t not in pos:
        pos.append(t)
print("distinct positions to re-ask: %d" % len(pos), flush=True)
survive = []
for ra, de in pos:
    body = {"outfields": ["redshift", "specprimary", "survey", "program",
                          "exptime", "specid", "data_release"],
            "search": [["ra", ra - D, ra + D], ["dec", de - D, de + D],
                       ["data_release", "DESI-DR1", "DESI-DR1"]]}
    res = spg.post("find", {"limit": 30}, body, 90, 0)
    recs = [x for x in (res.get("records", res) if isinstance(res, dict) else res)
            if isinstance(x, dict) and "redshift" in x]
    prim = [x for x in recs if x.get("specprimary")]
    bad = []
    for i in range(len(prim)):
        for j in range(i + 1, len(prim)):
            a, b = prim[i], prim[j]
            za, zb = a["redshift"], b["redshift"]
            if ((1 + max(za, zb)) / (1 + min(za, zb)) - 1 > 0.01
                    and a["survey"] == b["survey"]
                    and a["program"] == b["program"]):
                bad.append((za, zb, a["survey"], a["program"]))
    if bad:
        survive.append((ra, de, bad))
        print("  STILL BAD %.6f %+.6f %s" % (ra, de, bad[0]), flush=True)
print("\nof %d positions, still showing two same-phase primaries that "
      "disagree, with DESI-DR1 pinned: %d" % (len(pos), len(survive)), flush=True)
