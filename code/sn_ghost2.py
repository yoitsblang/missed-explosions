# missing-light test on candidates that are NOT in the public lists: brightest Nov 2017 - Dec 2018, dec > -30.  Control: same kind of candidate, brightest before mid 2017.  -> ghost2.json
import json,math,time,urllib.request,sys,random
from concurrent.futures import ThreadPoolExecutor as TP
P='F:/Clusters/nova/sn/'; N=json.load(open(P+'names.json')); t0=time.time(); OUT=set(json.load(open(P+'out.json'))); KN={c['id'] for c in json.load(open(P+'cand.json')) if c['known']}
EY=json.load(open(P+'far_eye.json')); LK=json.load(open(P+'far_look.json')); C={}
for f in('table.json','far_ok.json'):
    for x in json.load(open(P+f)):
        V=x.get('V')
        if x['id'] in N and x['id'] not in OUT or x['id'] in KN or not V or x['dec']<-30: continue
        k=min(V,key=lambda v:v[1]); C[x['id']]=(x['ra'],x['dec'],k[0],k[1],f[:5],EY.get(x['id']) or LK.get(x['id']) or '')
W={i:c for i,c in C.items() if 2017.83<=c[2]<2018.95}; Q=[i for i,c in C.items() if c[2]<2017.5]; random.seed(1); Q=random.sample(Q,min(len(Q),max(20,len(W)))); print(len(C),'candidates not public; in window',len(W),'control',len(Q),flush=True)
def g(u):
    for k in range(2):
        try: return json.load(urllib.request.urlopen(urllib.request.Request('https://api.alerce.online/ztf/v1/'+u,headers={'User-Agent':'research script'}),timeout=20))
        except Exception as e: er=repr(e)[:60]; time.sleep(2)
    return er
def job(i):
    if time.time()-t0>65: return i,'not reached'
    a,d=C[i][:2]; r=g(f'objects?ra={a}&dec={d}&radius=2.5&page_size=10')
    if isinstance(r,str): return i,r
    H=[]
    for o in r.get('items',[]):
        q=g(f"objects/{o['oid']}/lightcurve")
        if isinstance(q,str): return i,q
        T=q['detections']; y=[2018+(x['mjd']-58119)/365.25 for x in T]; H.append([o['oid'],round(math.hypot((o['meanra']-a)*math.cos(math.radians(d)),o['meandec']-d)*3600,2),len(T),sum(str(x['isdiffpos']) in('-1','f') for x in T),round(min(y),2),round(max(y),2)])
    return i,H
with TP(3) as p: R=dict(p.map(job,list(W)+Q))
json.dump(R,open(P+'ghost2.json','w')); clear=lambda H:[h for h in H if h[1]<.5 and h[2]>=10 and h[3]>=.98*h[2] and h[5]-h[4]>1]
for l,S in(('WINDOW',W),('CONTROL',Q)):
    ok=[i for i in S if not isinstance(R[i],str)]; print(l,'answered',len(ok),'of',len(S),'clear holes',sum(bool(clear(R[i])) for i in ok))
    for i in ok:
        if R[i] and (l=='WINDOW' or clear(R[i])): print('  ','HOLE' if clear(R[i]) else '    ',i,N.get(i,''),'%.4f %.4f peak %.2f G %.1f %s %r'%C[i],R[i])
print(round(time.time()-t0),'s; errors',{v for v in R.values() if isinstance(v,str)})
