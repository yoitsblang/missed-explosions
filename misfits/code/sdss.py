import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np,json,urllib.request,urllib.parse,time,csv,io
from concurrent.futures import ThreadPoolExecutor
S=np.load('sel.npz'); A=S['A']; m=(S['sig']<4)&~S['inq']; m|=(S['sig']<4)&S['inq']&(abs(S['z']-S['zq'])/(1+S['z'])>=.05); A=A[m]
def sql(q):
    e=None
    for v in('dr20','dr20','dr19'):
        try:
            t=urllib.request.urlopen(urllib.request.Request(f'https://skyserver.sdss.org/{v}/SkyServerWS/SearchTools/SqlSearch?'+urllib.parse.urlencode(dict(cmd=q,format='csv')),headers={'User-Agent':'research script'}),timeout=100).read().decode()
            L=t.splitlines(); L=L[1:] if L and L[0].startswith('#') else L; return v,list(csv.DictReader(L))
        except Exception as x: e=x,getattr(x,'read',lambda:b'')()[:300]; time.sleep(3)
    return str(e),[]
def f(s):
    v=','.join(f"('t{r['TARGETID']}',{r['TARGET_RA']:.6f},{r['TARGET_DEC']:.6f})" for r in A[s:s+25])
    return sql(f"SELECT t.q,s.specObjID,s.class,s.subClass,s.z,s.zWarning,s.plate,s.mjd,s.fiberID,s.sciencePrimary FROM (VALUES {v}) t(q,ra,dec) CROSS APPLY dbo.fGetNearbySpecObjEq(t.ra,t.dec,0.035) n JOIN SpecObjAll s ON s.specObjID=n.specObjID")
A=A[A['TARGET_DEC']>-22]; print(len(A)); print(f(0))
with ThreadPoolExecutor(2) as ex: X=list(ex.map(f,range(0,len(A),25)))
R=[r for _,x in X for r in x]; json.dump(R,open('sdss.json','w')); print(len(R),len({r['q'] for r in R}),set(str(v)[:80] for v,_ in X)); print(R[:2])
