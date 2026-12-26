# strict VizieR question: an error page is never read as "nothing found".  vz(params list) -> list of dicts, or raises
# (2026-12-26: the Harvard mirror answers HTTP 200 with "QUERY_STATUS=ERROR / Couldn't connect with server" when busy; that looked like an empty answer)
import urllib.request,urllib.parse,time
class Bad(Exception): pass
def raw(q,tries=12,to=60,host='https://vizier.cfa.harvard.edu'):
    e='?'
    for k in range(tries):
        try:
            s=urllib.request.urlopen(urllib.request.Request(host+'/viz-bin/asu-tsv?'+urllib.parse.urlencode(q),headers={'User-Agent':'research script'}),timeout=to).read().decode('utf8','replace')
            if 'QUERY_STATUS=ERROR' in s or 'STDB_ERR' in s or not ('MaxTuples' in s or '#Constraint' in s or '#Table' in s): e='status error'; time.sleep(min(20,1.5+k*1.5)); continue
            return s
        except Exception as x: e=repr(x)[:80]; time.sleep(min(20,2+2*k))
    raise Bad(e)
def vz(t,a,d,r,cols=None,extra=(),top=None,**k):
    q=[('-source',t),('-c',f'{a:.6f} {d:+.6f}'),('-c.rs',f'{r}')]+([('-out',cols)] if cols else [])+list(extra)+([('-out.max',str(top))] if top else [])
    L=[l for l in raw(q,**k).split('\n') if l and l[0]!='#']
    if len(L)<4: return []
    h=[x.strip() for x in L[0].split('\t')]; return [dict(zip(h,[x.strip() for x in l.split('\t')])) for l in L[3:]]
