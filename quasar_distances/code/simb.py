import json,csv,urllib.request,urllib.parse,io,time
from concurrent.futures import ThreadPoolExecutor
R=list(csv.DictReader(open(r'REPO\quasar_distances\corrected_quasars.csv',encoding='utf8')))
def tap(q):
    u='https://simbad.harvard.edu/simbad/sim-tap/sync?'+urllib.parse.urlencode(dict(request='doQuery',lang='adql',format='csv',query=q))
    for k in range(4):
        try: return list(csv.DictReader(io.StringIO(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research script'}),timeout=60).read().decode())))
        except Exception as e: s=e; time.sleep(3)
    return [{'err':repr(s)}]
def one(i):
    b=R[i:i+20]
    w=' OR '.join(f"CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{r['ra']},{r['dec']},0.0008))=1" for r in b)
    return tap(f"SELECT main_id,otype,rvz_redshift,rvz_bibcode,nbref,ra,dec FROM basic WHERE {w}")
with ThreadPoolExecutor(3) as ex: S=[x for v in ex.map(one,range(0,len(R),20)) for x in v]
json.dump(S,open('simbad.json','w')); print(len(S),[x for x in S if 'err' in x][:2])
import math
n=0;c={}
for r in R:
    zn=float(r['z_new']); a,d=float(r['ra']),float(r['dec'])
    m=[s for s in S if 'ra' in s and abs(float(s['dec'])-d)<.001 and abs((float(s['ra'])-a)*math.cos(math.radians(d)))<.001 and s['rvz_redshift']]
    ok=[s for s in m if abs(float(s['rvz_redshift'])-zn)/(1+zn)<.05]
    k=(r['certainty'],'SIMBAD right' if ok else 'SIMBAD wrong' if m else 'no z in SIMBAD'); c[k]=c.get(k,0)+1
    if ok and not r['right_value_known_before_from']: print('NEW KNOWN:',r['name'],r['certainty'],zn,[(s['main_id'],s['rvz_redshift'],s['rvz_bibcode']) for s in ok])
print(c)
