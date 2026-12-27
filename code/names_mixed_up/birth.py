# did the light of a late-typed explosion come at its "discovery date" or years later? -> birth.json
import json,numpy as np
from datetime import datetime as DT
mjd=lambda s:(DT.fromisoformat(s)-DT(1858,11,17)).total_seconds()/86400
C={c['n']:c for c in json.load(open('cls.json'))}; L={x['n']:x for x in json.load(open('late.json'))}; R=json.load(open('clslc.json')); out=[]; import collections; cnt=collections.Counter()
for n,o in R.items():
    c=C.get(n) or L[n]; d0=mjd(c['disc']); ts=[mjd(c['rec'])]
    if c.get('cls') and isinstance(c['cls'],str): ts.append(mjd(c['cls']))
    new=min(ts) if len(ts)>1 else ts[0]; cl=ts[-1]
    D=sorted({(q[0],q[1]):q for l in o.values() for q in l['det'] if q[4] in(1,'1','t')}.values())
    if not D: cnt['no ztf']+=1; continue
    t=np.array([q[0] for q in D]); m=np.array([q[2] for q in D]); 
    a=(t>d0-3)&(t<d0+150); 
    # episode around the filing / typing
    best=None
    for ref in ts:
        b=(t>ref-90)&(t<ref+90)&(t>d0+150)
        if best is None or b.sum()>best.sum(): best=b
    na,nb=int(a.sum()),int(best.sum()); fl=lambda k:float(np.sum(10**(-.4*(m[k]-20)))) if k.any() else 0.
    r=dict(n=n,t=c['t'],z=c['z'],disc=c['disc'][:10],rec=c['rec'][:10],cls=c.get('cls') if isinstance(c.get('cls'),str) else None,ra=c['ra'],de=c['de'],na=na,nb=nb,ma=float(m[a].min()) if na else None,mb=float(m[best].min()) if nb else None,start=float(t[best].min()) if nb else None,peak=float(t[best][m[best].argmin()]) if nb else None,oid=list(o),ntot=len(D),lag=c['lag'],int=c['int'],nights=int(len(set(np.floor(t[a]).astype(int)))),nb_=L.get(n,{}).get('nb'))
    r['k']='wrong year' if nb>=4 and fl(best)>4*fl(a) else ('both' if nb>=4 and na>=4 else ('old' if na>=4 else 'unclear')); cnt[r['k']]+=1; out.append(r)
json.dump(out,open('birth.json','w')); print(cnt)
for r in sorted(out,key=lambda r:(r['k'],r['disc'])):
    if r['k'] in('wrong year','both'): print(r['k'],r['n'],r['t'],r['z'],'disc',r['disc'],r['ma'] and round(r['ma'],1),f"n{r['na']}/{r['nights']}",'| real start',r['start'] and str(np.datetime64('1858-11-17')+np.timedelta64(int(r['start']),'D')),'peak',r['peak'] and str(np.datetime64('1858-11-17')+np.timedelta64(int(r['peak']),'D')),r['mb'] and round(r['mb'],1),'n',r['nb'],'rec',r['rec'],'cls',r['cls'],r['int'][:40],r['nb_'] or '')
