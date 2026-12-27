# Fink/LSST server, faults raised
import urllib.request,json,time
U='https://api.lsst.fink-portal.org'
def g(p,d,t=180,tries=3):
    for k in range(tries):
        try:
            r=urllib.request.Request(U+p,data=json.dumps(d).encode(),headers={'User-Agent':'research script','Content-Type':'application/json'}); return json.loads(urllib.request.urlopen(r,timeout=t).read())
        except urllib.error.HTTPError as e: er='HTTP %d %s'%(e.code,e.read()[:300])
        except Exception as e: er=repr(e)[:200]
        time.sleep(5)
    raise RuntimeError(er)
