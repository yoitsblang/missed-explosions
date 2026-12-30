"""Ask Astro Data Lab's TAP service, with patience: it often says
'too many clients already'. Writes the answer to a file."""
import sys, time, urllib.parse, urllib.request, io, os

URL = "https://datalab.noirlab.edu/tap/sync"


def ask(query, tries=80, pause=45):
    data = urllib.parse.urlencode({
        "REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv",
        "QUERY": query}).encode()
    last = ""
    for i in range(tries):
        try:
            req = urllib.request.Request(URL, data=data)
            with urllib.request.urlopen(req, timeout=600) as r:
                txt = r.read().decode("utf-8", "replace")
            if txt.lstrip().startswith("<?xml") or "QUERY_STATUS" in txt[:400]:
                last = txt[:400]
                print("busy (%d): %s" % (i + 1, last[-180:]), flush=True)
                time.sleep(pause)
                continue
            return txt
        except Exception as e:
            last = repr(e)
            print("error (%d): %s" % (i + 1, last), flush=True)
            time.sleep(pause)
    raise SystemExit("gave up: " + last)


if __name__ == "__main__":
    q = io.open(sys.argv[1], encoding="utf-8").read()
    out = ask(q)
    io.open(sys.argv[2], "w", encoding="utf-8", newline="\n").write(out)
    print("wrote %s, %d bytes, %d lines" %
          (sys.argv[2], len(out), out.count("\n")), flush=True)
