"""For every one of the 198 DESI self-disagreements, ask SPARCL what the
two rows actually are: exposure time, survey phase, primary flag, specid.

Entry 11 said the repeats are separate observations, one long and one
short. That was checked on the 33 objects that also had an SDSS spectrum.
This checks all 198, because one object found later has two rows with the
same specid and the same exposure time and two different redshifts.
"""
import io, os, sys, csv, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import spg

HERE = os.path.dirname(os.path.abspath(__file__))
D = 0.0005
rows = list(csv.DictReader(io.open(os.path.join(HERE, "self_disagree.csv"),
                                   encoding="utf-8")))
out = io.open(os.path.join(HERE, "self_meta.csv"), "w", encoding="utf-8",
              newline="\n")
out.write("ra,dec,n_rows,z,specprimary,survey,program,exptime,specid\n")
for k, r in enumerate(rows):
    ra, de = float(r["ra"]), float(r["dec"])
    body = {"outfields": ["ra", "dec", "redshift", "specprimary", "survey",
                          "program", "exptime", "specid"],
            "search": [["ra", ra - D, ra + D], ["dec", de - D, de + D]]}
    try:
        res = spg.post("find", {"limit": 30}, body, 90, 0)
        recs = res.get("records", res) if isinstance(res, dict) else res
        recs = [x for x in recs if isinstance(x, dict) and "redshift" in x]
        for x in recs:
            out.write("%.6f,%.6f,%d,%.6f,%s,%s,%s,%.1f,%s\n"
                      % (ra, de, len(recs), x["redshift"], x.get("specprimary"),
                         x.get("survey"), x.get("program"),
                         x.get("exptime") or 0, x.get("specid")))
    except Exception as e:
        out.write("%.6f,%.6f,ERR,,,,,,%s\n" % (ra, de, repr(e)[:60]))
    if k % 20 == 0:
        out.flush()
        print("%d of %d" % (k, len(rows)), flush=True)
out.close()
print("done", flush=True)
