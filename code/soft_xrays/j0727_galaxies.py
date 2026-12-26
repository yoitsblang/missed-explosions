# 60 galaxies as extended and as bright as J0727 on the same two chips: did they also look brighter in winter 2019/20?
import sys,json,csv,io,random,urllib.request,numpy as np
sys.path.insert(0,'../../unrep/tde/xs'); from snad import cone
from concurrent.futures import ThreadPoolExecutor
ra,de,t0,t1=111.80200,18.36721,58770,58910; P=[]
for a in (-.5,0,.5):
    for b in (-.5,0,.5):
        u=f'https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/stack.csv?ra={ra+a}&dec={de+b}&radius=0.28&pagesize=50000&columns=[raStack,decStack,rPSFMag,rKronMag,iPSFMag,iKronMag,primaryDetection]&primaryDetection=1&rKronMag.lt=19.1&rKronMag.gt=17.6'
        try: P+=list(csv.DictReader(io.StringIO(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research script'}),timeout=100).read().decode())))
        except Exception as e: print(repr(e)[:100])
P=np.array([[float(r[k]) for k in('raStack','decStack','rPSFMag','rKronMag')] for r in P]); print(len(P)); e=P[:,2]-P[:,3]; G=P[(e>.25)&(e<.55)&(P[:,2]>10)]; G=np.unique(G,axis=0); print('galaxies like it',len(G))
random.seed(2); L=random.sample(list(map(tuple,G)),min(110,len(G)))
def one(g):
    j=cone(g[0],g[1],1.3); O=[]
    if 'err' in j: return O
    for o,v in j.items():
        if not isinstance(v,dict): continue
        m=v['meta']; p=np.array([(x['mjd'],x['mag']) for x in v['lc'] if x.get('catflags',0)==0])
        if (m['fieldid'],m['rcid']) not in((1560,48),(1561,61)) or len(p)<25: continue
        w=(p[:,0]>=t0)&(p[:,0]<=t1)
        if w.sum()>5 and (~w).sum()>9: O.append((m['filter'],m['fieldid'],float(np.median(p[w,1])-np.median(p[~w,1])),float(np.median(p[:,1]))))
    return O
R={}
with ThreadPoolExecutor(3) as ex:
    for g,O in zip(L,ex.map(one,L)):
        for f,fi,d,m in O: R.setdefault((f,fi),[]).append((d,m,g[2]-g[3]))
for k,v in sorted(R.items()):
    v=np.array(v); d=np.sort(v[:,0]); print(k,len(v),'median %+.3f'%np.median(d),'scatter %.3f'%(1.4826*np.median(abs(d-np.median(d)))),'lowest',np.round(d[:5],3))
