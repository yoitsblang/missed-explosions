import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np,json,urllib.request,urllib.parse,time,csv,io
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
S=np.load('sel.npz'); A=S['A']; m=(S['sig']<4)&~S['inq']; m|=(S['sig']<4)&S['inq']&(abs(S['z']-S['zq'])/(1+S['z'])>=.05); A=A[m]; print(len(A))
F='known.json'; D=json.load(open(F)) if os.path.exists(F) else {}
B='https://ned.ipac.caltech.edu/NED::API/'
def vot(u):
    for k in range(3):
        try: t=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research script'}),timeout=60).read(); break
        except Exception as e: err=e; time.sleep(4)
    else: raise err
    x=ET.fromstring(t); ns=lambda s:s.split('}')[-1]; fl=[e.get('name') for e in x.iter() if ns(e.tag)=='FIELD']
    return [dict(zip(fl,[(c.text or '').strip() for c in tr])) for tr in x.iter() if ns(tr.tag)=='TR']
def one(r):
    k=str(r['TARGETID'])
    try: return k,vot(B+'ConeSearchByPosition?'+urllib.parse.urlencode(dict(LON=f"{r['TARGET_RA']:.6f}d",LAT=f"{r['TARGET_DEC']:.6f}d",RADIUS=0.0333)))
    except Exception as e: return k,{'err':repr(e)[:200]}
T=[r for r in A if not isinstance(D.get(str(r['TARGETID'])),list)]; t0=time.time()
with ThreadPoolExecutor(4) as ex:
    for n,(k,v) in enumerate(ex.map(one,T)):
        D[k]=v
        if n%100==0: print(n,round(time.time()-t0),'s',flush=True); json.dump(D,open(F,'w'))
        if time.time()-t0>1500: break
json.dump(D,open(F,'w')); print(len(D),sum(isinstance(v,dict) for v in D.values()),'errors',round(time.time()-t0),'s'); print(json.dumps(next(v for v in D.values() if v))[:900])
