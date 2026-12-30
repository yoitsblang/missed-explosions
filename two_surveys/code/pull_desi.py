"""Every DESI DR1 quasar with a clean redshift, from SPARCL, page by page.
Writes ra,dec,z as a plain CSV. Network only: no real processor work."""
import sys, io, time, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from spg import post

STEP = 50000
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "desi_qso.csv")
SPEC = sys.argv[1] if len(sys.argv) > 1 else "QSO"


def main():
    f = io.open(OUT if SPEC == "QSO" else OUT.replace("qso", SPEC.lower()),
                "w", encoding="utf-8", newline="\n")
    f.write("ra,dec,z\n")
    off = 0
    tot = 0
    while True:
        r = post("find", {"limit": STEP, "offset": off, "sort": "sparcl_id"},
                 {"outfields": ["ra", "dec", "redshift"],
                  "search": [["data_release", "DESI-DR1"],
                             ["spectype", SPEC],
                             ["redshift_warning", 0, 0]]}, 300)
        recs = [x for x in r if "ra" in x]
        if not recs:
            break
        for x in recs:
            f.write("%.6f,%.6f,%.6f\n" % (x["ra"], x["dec"], x["redshift"]))
        tot += len(recs)
        off += STEP
        print("%d rows" % tot, flush=True)
        if len(recs) < STEP:
            break
        time.sleep(1)
    f.close()
    print("done", tot, flush=True)


main()
