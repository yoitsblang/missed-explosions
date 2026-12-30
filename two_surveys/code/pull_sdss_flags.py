"""Every SDSS quasar spectrum from SkyServer, with the survey's own
quality flag kept this time: ra, dec, z, zWarning, class.

Same sample as before (the SpecObj view, which is already one row per
object), split by redshift so each query comes back inside the
synchronous time limit. One slice per run, so four can run at once.
"""
import io, os, sys, time
import urllib.request, urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://skyserver.sdss.org/dr18/SkyServerWS/SearchTools/SqlSearch"
CUTS = [(-0.01, 0.8), (0.8, 1.6), (1.6, 2.4), (2.4, 10.0)]


def ask(sql, tries=6):
    q = urllib.parse.urlencode({"cmd": sql, "format": "csv"})
    for k in range(tries):
        try:
            with urllib.request.urlopen(URL + "?" + q, timeout=600) as r:
                return r.read().decode("utf-8", "replace")
        except Exception as e:
            print("retry %d: %s" % (k + 1, e), flush=True)
            time.sleep(20)
    raise SystemExit("gave up")


def main():
    i = int(sys.argv[1])
    lo, hi = CUTS[i]
    sql = ("SELECT ra, dec, z, zWarning, class FROM SpecObj "
           "WHERE class = 'QSO' AND z > %g AND z <= %g" % (lo, hi))
    txt = ask(sql)
    out = os.path.join(HERE, "sdss_flag_%d.csv" % i)
    n = 0
    with io.open(out, "w", encoding="utf-8", newline="\n") as f:
        for line in txt.splitlines():
            if line.startswith("#") or not line.strip():
                continue
            f.write(line + "\n")
            n += 1
    print("slice %d (%g..%g): %d lines incl header" % (i, lo, hi, n), flush=True)


main()
