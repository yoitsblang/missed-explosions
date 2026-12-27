# random walk around the best solution (Metropolis, steps from the local curvature). python tbm.py <npz> <index by cost> <seed> <steps>
from tbf import *
f,ix,seed,N=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);z=np.load(f);i=np.argsort(z['c'])[ix];v=z['v'][i].copy();rng=np.random.default_rng(seed);t0=time.time()
for _ in range(2):
    q=least_squares(lambda u:F.res(v+u*SD),np.zeros(22),diff_step=1e-3,max_nfev=25);v=v+q.x*SD
c=2*q.cost;J=q.jac;cov=np.linalg.pinv(J.T@J+1e-3*np.eye(22));print('start',c,'errors',dict(zip(NM,(np.sqrt(np.diag(cov))*SD).round(5))),flush=True)
L=np.linalg.cholesky(cov+1e-12*np.eye(22));sc=2.38/22**.5*.7;u=np.zeros(22);S=[];na=0;best=(c,v.copy());ch=[]
for n in range(N):
    w=u+sc*(L@rng.normal(size=22))*(1 if rng.random()<.9 else .1);r=F.res(v+w*SD);cn=(r**2).sum()
    if np.log(rng.random())<(c-cn)/2: u,c=w,cn;na+=1
    if c<best[0]: best=(c,v+u*SD)
    S.append(u.copy());ch.append(c)
    if n%500==499:
        a=na/500;na=0;sc*=np.exp((a-.23)*(1.5 if n<6000 else 0.))
        if n<6000 and n>=1500: cv=np.cov(np.array(S[n//3:]).T)+1e-9*np.eye(22);L=np.linalg.cholesky(cv);
        print(n+1,'acc %.2f cost %.1f best %.1f step %.2f'%(a,c,best[0],sc),round(time.time()-t0),flush=True);np.savez(f'tbm_{seed}.npz',s=v+np.array(S)*SD,c=np.array(ch),best=best[1],cb=best[0])
print('END')
