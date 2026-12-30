"""SDSS imaging for every quasar spectrum, through the SpecPhoto view.
One redshift slice per run so four can go at once. Pre-registered in
Sky Hunt/joinz/RULES.md, entry 9."""
import io, os, sys, time
import urllib.request, urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://skyserver.sdss.org/dr18/SkyServerWS/SearchTools/SqlSearch"
CUTS = [(-0.01, 0.5), (0.5, 1.5), (1.5, 2.4), (2.4, 10.0)]
COLS = ("ra, dec, z, zWarning, type, psfMag_r, modelMag_r, "
        "modelMag_u, modelMag_g, modelMag_i")


def ask(sql, tries=6):
    q = urllib.parse.urlencode({"cmd": sql, "format": "csv"})
    for k in range(tries):
        try:
            with urllib.request.urlopen(URL + "?" + q, timeout=900) as r:
                return r.read().decode("utf-8", "replace")
        except Exception as e:
            print("retry %d: %s" % (k + 1, e), flush=True)
            time.sleep(25)
    raise SystemExit("gave up")


def main():
    i = int(sys.argv[1])
    lo, hi = CUTS[i]
    sql = ("SELECT %s FROM SpecPhoto WHERE class = 'QSO' AND z > %g AND z <= %g"
           % (COLS, lo, hi))
    txt = ask(sql)
    out = os.path.join(HERE, "sdss_photo_%d.csv" % i)
    n = 0
    with io.open(out, "w", encoding="utf-8", newline="\n") as f:
        for line in txt.splitlines():
            if line.startswith("#") or not line.strip():
                continue
            f.write(line + "\n")
            n += 1
    print("slice %d (%g..%g): %d lines incl header" % (i, lo, hi, n), flush=True)


main()
