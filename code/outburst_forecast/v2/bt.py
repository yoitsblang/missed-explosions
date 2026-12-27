# the past, month by month. python bt.py <part 0..n-1> <n>
import sys,zlib
from core import *
import time
p,n=int(sys.argv[1]),int(sys.argv[2]);R,X=stars();R=[r for r in R if zlib.crc32(r.o.encode())%n==p];END=int(X[0][-1]);print(len(R),'stars, exposures to',END,flush=True);O=[];D=[];rng=np.random.default_rng(5+p);t0=time.time()
for T in np.arange(59600,END-13,30):
    for r in R:
        v=r.view(T)
        if v is None: continue
        ok={w:T+w<=END and decided(v['deep'],T,T+w,MINOB[w]) for w in(14,30)}
        if not any(ok.values()): continue
        f=fit(v,T)
        if f is None: continue
        P,d=sim(f,T,(14,30),1500,rng);S=r.first(T,v)
        for q,w in enumerate((14,30)):
            if ok[w]: O.append((r.o,int(T),w,bool(S and S<T+w),*feats(T,v,f,P,w,q)))
        if f['nc']>=6 and f['s']<=.28:
            for k in(1.,1.2,1.4,1.6,1.8):
                _,d=sim(f,T,(14,30),1500,rng,k)
                if d[2]-T<=90 and d[2]<END and decided(v['deep'],T,d[2]+1,4,9): D.append((r.o,int(T),S or 1e9,*d,exp(f['mu']),f['s'],f['nc'],k))
    print(T,len(O),len(D),round(time.time()-t0),flush=True)
json.dump(O,open(f'bt_{p}.json','w'));json.dump(D,open(f'btd_{p}.json','w'));print('END')
