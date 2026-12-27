# exact mid-eclipse date, period, length and depth from single ZTF exposures (trapezoid), with Gaia's period and date as the prior. TESS is not used here.
import json,sys,os,numpy as np
from ana import *
def expo(d):
    X=[]
    for fi,f in enumerate(('zg','zr','zi')):
        T=[];M=[];E=[]
        for v in d.values():
            if v['f']!=f or v['n']<20: continue
            t=np.array(v['t'])+.0008;m=np.array(v['m']);T.append(t);M.append(m-np.median(m))   # SNAD times are heliocentric UTC (checked against IRSA hjd 27 Dec 2026); +69 s = the clock of TESS (TDB)
            E.append(np.array(v['e']))
        if not T: continue
        T=np.concatenate(T);M=np.concatenate(M);E=np.concatenate(E);j=np.argsort(T);T,M,E=T[j],M[j],E[j];n=np.floor(T);u=np.unique(n)
        a=np.array([(T[n==x].mean(),np.median(M[n==x])) for x in u]);b=np.array([np.median(a[max(0,k-20):k+21,1]) for k in range(len(a))]);r=M-np.interp(T,a[:,0],b);rn=a[:,1]-b;s=1.4826*np.median(np.abs(rn))+.004;se=1.4826*np.median(np.abs(r))
        X.append(np.stack([T,r,np.hypot(np.full(len(T),max(s,se)),np.maximum(E-se,0)),np.full(len(T),fi)],1))
    return np.concatenate(X)
def shape(dt,D,q):
    # 1 inside, falling to 0 at half length D/2; q = share of the length that is flat
    x=np.abs(dt);h=D/2;return np.clip((h-x)/np.maximum(h*(1-q),1e-3),0,1)
def chi(X,T,P,D,q,n0,T0r,cap=20.):
    # one common depth, each filter may differ from it by about 30 % (a single night may not have its own depth)
    dt=X[:,0]-T;dt=dt-P*np.round(dt/P);s=shape(dt,D,q);w=1/X[:,2]**2;y=X[:,1];fi=X[:,3].astype(int);g=np.ones(len(X),bool);dep=[0,0,0]
    for _ in range(3):
        W=w*g;sxx=np.bincount(fi,W*s*s,3);sxy=np.bincount(fi,W*s*y,3)
        if sxx.sum()<=0: break
        a0=max(0,sxy.sum()/sxx.sum())
        if a0<=0: dep=[0,0,0];break
        L=1/(.3*a0)**2;dep=np.maximum(0,(sxy+a0*L)/(sxx+L));a0=dep[sxx>0].mean();L=1/(.3*max(a0,1e-3))**2;dep=np.maximum(0,(sxy+a0*L)/(sxx+L));r=(y-np.asarray(dep)[fi]*s)**2*w;g=r<cap
    dep=np.asarray(dep,float);r=(y-dep[fi]*s)**2*w;c=np.minimum(r,cap).sum();a0=dep.mean()
    if a0>0: c+=(((dep-a0)/(.3*a0))**2).sum()
    return c,dep.tolist()
def fit(X,K,P0,sP,tc,st,du,N=16000,seed=1):
    # K start; prior: P0,sP; date tc +- st at orbit 0
    rng=np.random.default_rng(seed);k=K['n0'];T,P=K['T'],K['P'];sP=max(sP,1e-4)
    near=np.abs((X[:,0]-T)-P*np.round((X[:,0]-T)/P))<max(4*du,3)+min(4*sP*np.max(np.abs((X[:,0]-T)/P)),40);Y=X[near]
    def lp(v):
        T,P,lD,q=v;D=np.exp(lD)
        if not(0<=q<.95 and .03<D<60): return -1e99,None
        c,dep=chi(Y,T,P,D,q,k,T);e=(T-tc-k*P)/st;return -.5*c-.5*((P-P0)/sP)**2-.5*e*e/1.5-.5*((lD-np.log(du))/.7)**2,dep
    best=None;sT=max(du/3,.05)
    for D in(du*.5,du,du*1.7):
        for a in np.linspace(-1.5,1.5,25):
            for b in np.linspace(-1,1,9):
                v=np.array([T+a*sT*1.5,P+b*min(3*K['eP']+1e-3,3*sP),np.log(D),.3]);l=lp(v)[0]
                if best is None or l>best[0]: best=(l,v)
    # differential-evolution chains
    nc=14;x=best[1]+rng.normal(size=(nc,4))*np.array([sT*.2,max(K['eP'],1e-4)*.3,.15,.1]);x[:,3]=np.clip(x[:,3],.01,.9);L=[lp(v) for v in x];S=[];dd=[]
    for it in range(N//nc):
        for c in range(nc):
            a,b=rng.choice(nc,2,replace=False);g=1. if it%10==0 else 2.38/8**.5*rng.uniform(.3,1.2);v=x[c]+g*(x[a]-x[b])+rng.normal(size=4)*np.array([1e-4,1e-6,1e-3,1e-3]);l=lp(v)
            if np.log(rng.random())<l[0]-L[c][0]: x[c]=v;L[c]=l
        if it>N//nc*.35: S.append(x.copy());dd.append([l[1] for l in L])
    S=np.concatenate(S);dd=np.concatenate(dd);c0=np.minimum(Y[:,1]**2/Y[:,2]**2,20).sum();c1=min(chi(Y,*[s[0],s[1],np.exp(s[2]),s[3]],k,0)[0] for s in S[::max(1,len(S)//200)])
    return S,dd,c0-c1
def nxt(S,a,b):
    # dates between a and b with 1- and 2-sigma ranges
    T,P=np.median(S[:,0]),np.median(S[:,1]);R=[]
    for n in range(int(np.ceil((a-T)/P)),int(np.floor((b-T)/P))+1):
        q=np.percentile(S[:,0]+n*S[:,1],[2.3,15.9,50,84.1,97.7]);R.append([n]+q.round(3).tolist())
    return R
if __name__=='__main__':
    o=load();g=geom(o);ix={i:k for k,i in enumerate(o['id'])};F=json.load(open('fin.json'));out=json.load(open('fits.json')) if os.path.exists('fits.json') else {}
    only=[int(a) for a in sys.argv[1:] if a.isdigit()]
    for s in F:
        i=s['id'];k=ix[i]
        if only and i not in only: continue
        if str(i) in out and not only and out[str(i)].get('ev')==len(s['ev']): continue
        X=expo(json.load(open(f'lc/{i}.json')));r=dict(ev=len(s['ev']),fit={})
        for j,K in enumerate(s['K'],1):
            if not K: continue
            du=max(g[f'd{j}'][k],.15);S,dd,gain=fit(X,K,o['period'][k],o['period_error'][k],T0+g[f't{j}'][k],max(g['st'][k],.05),du)
            p=lambda a:np.percentile(a,[15.9,50,84.1]).round(4).tolist();r['fit'][j]=dict(T=p(S[:,0]),P=np.percentile(S[:,1],[15.9,50,84.1]).round(5).tolist(),D=p(np.exp(S[:,2])),q=p(S[:,3]),dep=np.median(dd,0).round(3).tolist(),gain=round(float(gain),1),orb=K['orb'],past=nxt(S,58200,61400),next=nxt(S,61400,62136))
            q=r['fit'][j];np.save(f'smp/{i}_{j}.npy',S[::5].astype('f8'));print(i,j,'orbits',K['orb'],'T %.3f (%.3f)'%(q['T'][1],(q['T'][2]-q['T'][0])/2),'P %.4f (%.4f)'%(q['P'][1],(q['P'][2]-q['P'][0])/2),'len %.2f (%.2f)'%(q['D'][1],(q['D'][2]-q['D'][0])/2),'depth',q['dep'],'gain',q['gain'],'next',[(x[3],round((x[4]-x[2])/2,2)) for x in q['next'][:2]],flush=True)
        out[str(i)]=r;json.dump(out,open('fits.json','w'))
