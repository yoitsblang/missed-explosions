# back-test with observed nights from the exposure list; what is known at time T is only what could have been known then
import json,numpy as np,sys,zlib
from math import sqrt,log,exp
LAG=60; R=json.load(open('ob2.json'))
for r in R.values():
    r['nt']=np.array(r['nt']);r['al']=np.array(r['al']);r['kd']=np.array([k[0] for k in r['kn']]) if r['kn'] else np.array([],int);r['kk']=np.array([k[1] for k in r['kn']]) if r['kn'] else np.array([])
def known(r,T): return np.unique(np.concatenate([r['nt'][r['nt']<T-LAG],r['al'][r['al']<T],r['kd'][(r['kk']<T)&(r['kd']<T)]]))
def fit(r,T):
    E=[e for e in r['E'] if e[0]<T];ob=known(r,T)
    if len(E)<4 or len(ob)<60: return None
    I=[]
    for a,b in zip(E[:-1],E[1:]):
        o=ob[(ob>=a[0])&(ob<=b[0])];I.append((b[0]-a[0],np.max(np.diff(np.concatenate([[a[0]],o,[b[0]]])))))
    clean=np.array([i for i,g in I if g<max(8,.35*i)]);span=np.minimum(np.diff(ob),15).sum();rate=len(E)/max(span,1)
    if len(clean)>=3: mu=np.median(np.log(clean));s=1.4826*np.median(np.abs(np.log(clean)-mu));n=len(clean);s=sqrt((n*s*s+4*.45**2)/(n+4))
    else: mu=log(1/rate);s=.6
    return dict(E=E,ob=ob,rate=rate,mu=mu,s=max(s,.08),nc=len(clean))
def sim(f,T,H,nsim,rng):                                             # weighted next starts: matrix of hits per window end + first start after T
    last=f['E'][-1][0];ob=f['ob'][f['ob']>last+3];t=np.full(nsim,last);w=np.ones(nsim);hit=np.zeros((len(H),nsim),bool);nx=np.full(nsim,np.nan)
    for k in range(600):
        t=t+np.exp(rng.normal(f['mu'],f['s'],nsim))
        if len(ob):
            j=np.searchsorted(ob,t);seen=(j<len(ob))&(ob[np.minimum(j,len(ob)-1)]-t<3)&(t<T);w=np.where(seen,w*.05,w)
        for q,h in enumerate(H): hit[q]|=(t>=T)&(t<T+h)
        m=np.isnan(nx)&(t>=T);nx[m]=t[m]
        if (t>T+max(H)).all() and not np.isnan(nx).any(): break
    i=np.argsort(nx);c=np.cumsum(w[i])/w.sum();return [float((w*h).sum()/w.sum()) for h in hit],[float(nx[i][np.searchsorted(c,q)]) for q in(.1,.5,.9)]
def decided(nt,a,b,minob):
    n=nt[(nt>=a)&(nt<b)]
    return len(n)>=minob and max(np.diff(np.concatenate([[a],n,[b]])))<=(b-a)*.5
MINOB={14:4,30:6}
if __name__=='__main__':
    X=[];Dt=[];rng=np.random.default_rng(5)
    for T in np.arange(59600,61310,30):
        for o,r in R.items():
            ok={w:T+w<=61340 and decided(r['nt'],T,T+w,MINOB[w]) for w in(14,30)}
            if not any(ok.values()): continue
            f=fit(r,T)
            if f is None: continue
            P,d=sim(f,T,(14,30),1500,rng);age=T-f['ob'][-1];ph=(T-f['E'][-1][0])/exp(f['mu']);S=[e[0] for e in r['E'] if e[0]>=T]
            for q,w in enumerate((14,30)):
                if ok[w]: X.append((o,int(T),w,bool(S and S[0]<T+w),1-exp(-f['rate']*w),P[q],f['s'],f['mu'],f['nc'],ph,int(age)))
            if f['nc']>=6 and f['s']<=.28 and d[2]-T<=90 and d[2]<61340:            # date forecast: only judged where the field was watched all the way to the end of the range
                n=r['nt'][(r['nt']>=T)&(r['nt']<d[2])]
                if len(n)>=4 and max(np.diff(np.concatenate([[T],n,[d[2]]])))<=9: Dt.append((o,int(T),S[0] if S else 1e9,*d,exp(f['mu']),f['s'],f['nc'],int(age)))
        print(T,len(X),len(Dt),flush=True)
    json.dump(X,open('bt3.json','w'));json.dump(Dt,open('bt3d.json','w'));print('END')
