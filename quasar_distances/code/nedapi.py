import json,csv,urllib.request,urllib.parse,time,os,sys
from concurrent.futures import ThreadPoolExecutor
import xml.etree.ElementTree as ET
P=r'REPO\quasar_distances\corrected_quasars.csv'
R=list(csv.DictReader(open(P,encoding='utf8')))
F='nedapi.json'; D=json.load(open(F)) if os.path.exists(F) else {}
B='https://ned.ipac.caltech.edu/NED::API/'
def vot(u):
    for k in range(3):
        try:
            t=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research script'}),timeout=60).read(); break
        except Exception as e:
            err=e; time.sleep(4)
    else: raise err
    x=ET.fromstring(t); ns=lambda s:s.split('}')[-1]
    fl=[e.get('name') for e in x.iter() if ns(e.tag)=='FIELD']
    return [dict(zip(fl,[(c.text or '').strip() for c in tr])) for tr in x.iter() if ns(tr.tag)=='TR']
def one(r):
    try:
        c=vot(B+'ConeSearchByPosition?'+urllib.parse.urlencode(dict(LON=r['ra']+'d',LAT=r['dec']+'d',RADIUS=0.0667)))
        return r['name'],c
    except Exception as e: return r['name'],{'err':repr(e)[:200]}
T=[r for r in R if r['name'] not in D or isinstance(D[r['name']],dict)]
n=int(sys.argv[1]) if len(sys.argv)>1 else len(T)
t0=time.time()
with ThreadPoolExecutor(3) as ex:
    for k,v in ex.map(one,T[:n]): D[k]=v
json.dump(D,open(F,'w')); print(len(D),'have',sum(isinstance(v,dict) for v in D.values()),'errors',round(time.time()-t0),'s')
if n<5: print(json.dumps(list(D.values())[-1])[:1800])
