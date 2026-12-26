# long ones whose alerts are really ONE flare (<200 d) + a few stray ones years apart -> stray.json ; trimmed copies go to d/ and left.json (key stray=1)
import json,os
P='F:/Clusters/nova/unrep/'; L=json.load(open(P+'left.json')); H={x['oid'] for x in L}; S={}; n=0; ex=L[0]
for f in os.listdir(P+'dl'):
    o=f[:-5]; 
    try: d=json.load(open(P+'dl/'+f))
    except Exception: continue
    n+=1; D=sorted(d['det'],key=lambda x:x['mjd']); 
    if not D: continue
    E=[[D[0]]]
    for a,b in zip(D,D[1:]):
        if b['mjd']-a['mjd']>60: E.append([])
        E[-1].append(b)
    E.sort(key=lambda e:-len({int(x['mjd']) for x in e})); m=E[0]; N=len({int(x['mjd']) for x in m}); r=len({int(x['mjd']) for e in E[1:] for x in e}); pos=sum(x['isdiffpos'] in(1,'1','t') for x in m)/len(m); sp=m[-1]['mjd']-m[0]['mjd']
    if N>=5 and pos>.95 and sp<200 and r<=max(2,.12*N) and r>0: S[o]=dict(N=N,r=r,span=round(sp),t=[m[0]['mjd'],m[-1]['mjd']],stray=[[round(x['mjd']),x['fid'],round(x['magpsf'],1),x['isdiffpos'],x.get('rb')] for e in E[1:] for x in e],inleft=o in H)
json.dump(S,open(P+'stray.json','w')); print(n,len(S),sum(v['inleft'] for v in S.values())); print(json.dumps(ex)[:500]); print(list(S.items())[:3])
