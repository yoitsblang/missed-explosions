# rank all near pairs: same light twice (dup) or two explosions (twin)? uses nlc.json (cone per entry) -> twins.json
import json,numpy as np
N=json.load(open('near.json')); R=json.load(open('nlc.json')); ent=json.load(open('../rocks/ent.json'))
ty=lambda q:bool(q) and q.startswith(('SN','SLSN','TDE'))
lines=set(); 
for k in json.load(open('../lines/lines.json')):
    for n in k: lines.add(ent[n][0])
def groups(o,x,t0,t1):
    r0,d0=x[2],x[3]; c=np.cos(np.radians(d0)); G=[]
    for oid,l in (R.get(x[0]) or {}).items():
        d=[q for q in l['det'] if q[4] in(1,'1','t')]; w=[q for q in d if t0-30<q[0]<t1+150]
        if not w: continue
        X=np.array([(q[7]-r0)*3600*c for q in w]); Y=np.array([(q[8]-d0)*3600 for q in w]); m=np.array([q[2] for q in w]); t=np.array([q[0] for q in w])
        G.append(dict(o=oid,n=len(w),ra=float(np.median([q[7] for q in w])),de=float(np.median([q[8] for q in w])),e=float(np.hypot(X.std(),Y.std())/np.sqrt(len(w))+.07),off=float(np.hypot(np.median(X),np.median(Y))),t0=float(t.min()),t1=float(t.max()),m=float(m.min()),tm=float(t[m.argmin()]),old=sum(q[0]<t0-60 for q in d),late=sum(q[0]>t1+400 for q in d),core=float(np.nanmedian([q[9] if q[9] is not None else np.nan for q in w]))))
    G.sort(key=lambda g:(g['off']>1.7,-g['n'])); return G
out=[]
for o in N:
    a,b=o['a'],o['b']; ta,tb=a[5]+40587,b[5]+40587
    ga,gb=groups(o,a,ta,tb),groups(o,b,ta,tb); rec=dict(o,ga=ga,gb=gb,line=a[0] in lines or b[0] in lines,typed=(ty(a[1]),ty(b[1])))
    k='?'
    A=[g for g in ga if g['off']<1.7 and g['n']>=3]; B=[g for g in gb if g['off']<1.7 and g['n']>=3]; best=None
    for g in A:
        for h in B:
            if g['o']==h['o']: continue
            s=np.hypot((g['ra']-h['ra'])*np.cos(np.radians(g['de'])),g['de']-h['de'])*3600
            if s>1.6 and s>4*np.hypot(g['e'],h['e']) and (best is None or min(g['n'],h['n'])>best[3]): best=(g,h,float(s),min(g['n'],h['n']))
    if best: k='twin'; rec['best']=best
    elif rec['typed']==(True,True) and o['s']>4: k='twin-typed'
    elif o['s']<4: k='dup?'
    rec['k']=k; out.append(rec)
json.dump(out,open('twins.json','w')); import collections; print(collections.Counter(r['k'] for r in out))
for r in sorted(out,key=lambda r:-sum(r['typed'])):
    if r['k'].startswith('twin') and not r['line']:
        a,b=r['a'],r['b']; g=r.get('best'); print(a[0],a[1] or '-','|',b[0],b[1] or '-',f"| {r['s']:.1f}\" {r['D'] or 0:.0f}kpc dt{r['dt']:.0f} z{r['z']}",f"| {g[0]['o']} n{g[0]['n']} {g[0]['m']:.1f}@{g[0]['tm']-58000:.0f} old{g[0]['old']}/{g[0]['late']} core{g[0]['core']:.1f} | {g[1]['o']} n{g[1]['n']} {g[1]['m']:.1f}@{g[1]['tm']-58000:.0f} old{g[1]['old']}/{g[1]['late']} core{g[1]['core']:.1f}" if g else '| types only',round(a[2],4),round(a[3],4))
