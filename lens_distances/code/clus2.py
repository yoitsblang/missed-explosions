# chance test for clus.py: same lookup at 6 shifted places per lens (0.2 deg away), same distance asked
import json,math,time,urllib.request,urllib.parse
from concurrent.futures import ThreadPoolExecutor as T
S=json.load(open('spx/given.json')); C=['J/ApJS/272/39/table2','J/ApJS/253/56/clusters','J/ApJ/807/178/table3']
def rows(t):
    o=[]; tab=hd=None; st=0
    for l in t.split('\n'):
        if l.startswith('#Name'): tab=l.split(':')[1].strip(); hd=None; continue
        if l.startswith('#') or not l.strip(): continue
        c=[x.strip() for x in l.split('\t')]
        if hd is None: hd=c; st=0; continue
        if st<2: st+=1; continue
        d=dict(zip(hd,c)); z=[d.get(k) for k in ('zCl','zspec','zsp','zphot','zph','zphotB','zspecB')]; z=[float(v) for v in z if v and 0<float(v)<3]
        if z: o.append((float(d['_r']),z,tab))
    return o
def q(a):
    s,ra,de=a; u='https://vizier.idia.ac.za/viz-bin/asu-tsv?'+urllib.parse.urlencode({'-source':','.join(C),'-c':'%f %+f'%(ra,de),'-c.rs':'90','-out.max':'20','-out.add':'_r','-out.all':''})
    for i in range(4):
        try: return a,rows(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research script'}),timeout=90).read().decode('utf8','replace'))
        except Exception as e: x=repr(e); print(x[:90],flush=True); time.sleep(4)
    return a,None
J=[(s,s[1],s[2]) for s in S]+[(s,s[1]+.2*math.cos(k*math.pi/3)/math.cos(math.radians(s[2])),s[2]+.2*math.sin(k*math.pi/3)) for s in S for k in range(6)]
with T(3) as p: R=list(p.map(q,J))
json.dump(R,open('spx/clus2.json','w')); nf=sum(r[1] is None for r in R); print('failed',nf); assert nf<6,'too many failed lookups, no result'
for w in (.03,.04,.05):
    def hit(s,o): return [x for x in o or [] if any(abs(z-s[4])<=w*(1+s[4]) for z in x[1])]
    a=[(s[0],s[4],hit(s,o)) for (s,_,_),o in R[:len(S)]]; b=[bool(hit(s,o)) for (s,_,_),o in R[len(S):]]
    print('within %.2f(1+z): lenses %d of %d, empty places %d of %d; any cluster: %d, %d'%(w,sum(bool(x[2]) for x in a),len(a),sum(b),len(b),sum(bool(o) for _,o in R[:len(S)]),sum(bool(o) for _,o in R[len(S):])))
    if w==.04:
        for x in a:
            if x[2]: print('   ',x[0],x[1],[(round(r),z,t[-12:]) for r,z,t in x[2]])
