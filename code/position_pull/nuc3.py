# our own events: could an "off-centre" one sit in the core after all? compare with brightenings of quasars on the same quarter with a similar core/extra-light ratio
import json,csv,numpy as np
B=json.load(open('qbins.json')); C=json.load(open('abins.json')); B={str(q):B.get(str(q),[])+C.get(str(q),[]) for q in range(64)}; O=json.load(open('nuc2.json')); R='../../'; own={}
for f in('list','possible'):
    for r in csv.DictReader(open(R+f+'.csv',encoding='utf8')): own[r['ztf_object']]=(f,r)
out=[]
for x in O:
    if x[4] is None or x[8]<.6: continue
    o,q,E,N,_,r,n,_,rt,sl=x; b=[v for v in B[str(q)] if v[0]>58781 and v[5]>0 and rt/1.7<10**(.4*v[4])<rt*1.7]
    if len(b)<25: continue
    e=np.array([v[2] for v in b]); m=np.array([v[3] for v in b]); 
    if np.hypot(E,N)<.35: continue
    lo,hi=np.percentile(e,[4,96]); ln,hn=np.percentile(m,[4,96]); pull=np.median(e)
    if lo<E<hi and ln<N<hn and abs(pull)>.15 and np.sign(pull)==np.sign(E): out.append((o,own[o][0],q,E,N,round(rt,1),round(float(pull),2),round(lo,2),round(hi,2),r,len(b)))
out.sort(key=lambda x:-abs(x[6]))
for x in out: print(x)
print(len(out)); json.dump(out,open('nuc3.json','w'),default=float); r=own[out[0][0]][1]; print(list(r))
for x in out: r=own[x[0]][1]; print(x[0],{k:r[k] for k in r if k in('class','kind','type','why','sn_type','host','note','remark','first_seen','peak_mag','reported_elsewhere','elsewhere')} or r)
