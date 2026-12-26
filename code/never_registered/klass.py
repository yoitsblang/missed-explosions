# how well is each remaining flare seen? -> klass.json
import json,math,numpy as np,collections
P='F:/Clusters/nova/unrep/'; J=json.load(open(P+'judged.json')); PS=json.load(open(P+'ps1.json')); O={}
for o,v in J.items():
    if v['why']: continue
    d=json.load(open(P+'d/'+o+'.json')); N=collections.defaultdict(list)
    for x in d['det']:
        if x['isdiffpos'] in(1,'1','t') and x['fid'] in(1,2): N[(int(x['mjd']),x['fid'])].append(x['magpsf'])
    B={f:sorted((k[0],float(np.median(m))) for k,m in N.items() if k[1]==f) for f in(1,2)}; nights=len({k[0] for k in N}); best=None
    for f,L in B.items():
        if len(L)<4: continue
        m=np.array([x[1] for x in L]); t=np.array([x[0] for x in L]); s=np.array([np.median(m[max(0,i-1):i+2]) for i in range(len(m))]); i=int(s.argmin()); pk=s[i]
        r=max([x for x in m[:i]]+[pk])-pk; lim=[q[2] for q in d['non'] if q[1]==f and t[i]-45<q[0]<t[i]]; r2=max([x for x in lim if x>pk+.5],default=pk)-pk if lim else 0; fall=max([x for x in s[i:]]+[pk])-pk
        c=dict(f='gr'[f-1],pk=round(float(pk),2),tpk=int(t[i]),rise=round(float(max(r,r2)),2),fall=round(float(fall),2),n=len(L))
        if best is None or (c['rise']>.5)+(c['fall']>.5)+c['n']/1000>(best['rise']>.5)+(best['fall']>.5)+best['n']/1000: best=c
    q=[r for r in PS.get(o,[]) if r[0]<.6]; pt=bool(q) and max([q[0][i]-q[0][i+4] for i in(1,2,3) if q[0][i]>0 and q[0][i+4]>0] or [9])<.2 and min(x for x in q[0][1:5]+[99] if x>0)<21.6
    O[o]=dict(nights=nights,best=best,point=pt,host='galaxy' if v['host'] else 'none' if v['near'] else 'nodata',b=v['b'])
json.dump(O,open(P+'klass.json','w'))
C=collections.Counter()
for o,k in O.items():
    b=k['best']; g=b and b['rise']>=.5 and b['fall']>=.5 and k['nights']>=8 and not k['point']; C[('A' if g else 'B'),k['host']]+=1
print(C); print('point',sum(k['point'] for k in O.values())); print('nights',np.percentile([k['nights'] for k in O.values()],[5,25,50,75,95])); print('no best',[o for o,k in O.items() if not k['best']][:20])
print('low lat b<5 no galaxy',[o for o,k in O.items() if abs(k['b'])<8 and k['host']!='galaxy'])
