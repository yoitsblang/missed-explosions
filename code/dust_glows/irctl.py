# control for irhunt.py: ordinary quiet galaxies (ctl_gal.json) through exactly the same two tests (season OR 60 days) -> irctl.json, irctl.log
import json,os,random,numpy as np
from concurrent.futures import ThreadPoolExecutor
from snad import cone; from xhunt import groups,table,hits; from xknown import fine,fh
P='irctl.json'; O=json.load(open(P)) if os.path.exists(P) else {}
G=json.load(open('ctl_gal.json')); random.seed(5); L=[tuple(g) for v in G.values() for g in random.sample(v,min(25,len(v)))]; random.shuffle(L); print(len(L),flush=True)
def one(g):
    j=cone(g[0],g[1],1.6); return g,(None if 'err' in j else [(round(a,5),round(e,5),{str(s):q for s,q in table(V).items()},fine(V)) for a,e,V in groups(j)])
with ThreadPoolExecutor(2) as ex:
    for i,(g,A) in enumerate(ex.map(one,[g for g in L if f'{g[0]}_{g[1]}' not in O])):
        if A is None: continue
        O[f'{g[0]}_{g[1]}']=A
        for a,e,T,R in A:
            h=hits({int(k):v for k,v in T.items()}); x=fh(R)
            if h or x: print('CTL',g,'season',h,'fine',x[:4],len(x),flush=True)
        if i%50==0: json.dump(O,open(P,'w'),default=float); print(i,flush=True)
json.dump(O,open(P,'w'),default=float); n=sum(1 for v in O.values() if any(len(t[2])>=3 and any('zg' in q and 'zr' in q for q in t[2].values()) for t in v)); print('END testable',n)
