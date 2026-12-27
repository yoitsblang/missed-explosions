# second detections: which asteroid?
import json,numpy as np,datetime as dt
import ana; ana.Z=np.load('ent_sec.npz')['e']; ana.M=json.load(open('ent_sec.json')); import par; par.Z=ana.Z; par.M=ana.M
O=par.go('sec'); N=ana.M; Z=ana.Z; H={}
for x in O:
    t=x['top']
    if t and np.hypot(t[0],t[1])<2.5 and abs(x['mag']-x['V']+.15)<1.5: H.setdefault(x['n'],[]).append((x['rock'],round(float(np.hypot(*t[:2])),2),round(x['mag']-x['V'],2)))
E={}
for i,n in enumerate(N): E.setdefault(n[0],[]).append(i)
two=0;R=[]
for k,I in E.items():
    I.sort(key=lambda i:Z[i,0]); f=lambda j:(dt.datetime(2000,1,1,12)+dt.timedelta(j-2451545)).strftime('%Y-%m-%d'); rows=[(f(Z[i,0]),round(float(Z[i,3]),2),N[i][8],H.get(i)) for i in I]; days=len({r[0] for r in rows}); rk={h[0] for r in rows if r[3] for h in r[3]}; free=len({r[0] for r in rows if not r[3]}); R.append((k,N[I[0]][6],days,sorted(rk),free,rows))
two=[r for r in R if len(r[3])>1]; print('entries',len(R),'with two asteroids',len(two))
for r in sorted(two,key=lambda r:r[4]): print(r[:5],[x for x in r[5]][:6])
json.dump(R,open('two.json','w'))
print('one asteroid on several nights',[(r[0],r[2],r[3]) for r in R if len(r[3])==1 and sum(1 for x in {y[0] for y in r[5] if y[3]})>1])
print('unexplained nights',np.bincount([min(r[4],10) for r in R]))
