# polish: python tbq.py <npz> <seed> <minutes> ; starts from all solutions below best+400, LM until nothing moves, then small kicks
from tbf import *
f,seed,tl=sys.argv[1],int(sys.argv[2]),float(sys.argv[3])*60;z=np.load(f);rng=np.random.default_rng(seed);t0=time.time();o_=np.argsort(z['c']);S=[(z['c'][i],z['v'][i]) for i in o_ if z['c'][i]<z['c'].min()+1300];D=[]
def lm(v,n=25):
    q=least_squares(lambda u:F.res(v+u*SD),np.zeros(22),diff_step=1e-3,max_nfev=n);return 2*q.cost,v+q.x*SD
def note(c,v,w): D.append((c,v));print('%s %.1f %d s'%(w,c,time.time()-t0),dict(zip(NM,[round(float(x),4) for x in v])),flush=True);np.savez(f'tbq_{seed}.npz',c=[d[0] for d in D],v=[d[1] for d in D])
for c,v in S:
    for r in range(4):
        c1,v1=lm(v)
        d=c-c1;c,v=c1,v1
        if d<1: break
    note(c,v,'polished')
while time.time()-t0<tl:
    D.sort(key=lambda d:d[0]);c,v=D[0];w=v+rng.normal(size=22)*SD*rng.choice([.1,.3,1.])
    if rng.random()<.3: j=[(0,1),(3,4),(6,7)];
    else: j=[]
    for a,b in j: w[a],w[b]=w[b],w[a]
    c,w=lm(w,40);note(c,w,'kick')
