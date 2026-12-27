# outburst forecast, version 2: one star = all its ZTF numbers; every quantity at time T from data before T only
import json,glob,os,csv,collections,numpy as np
from math import log,exp,sqrt
LAG=62                                                   # days until the exposure list is public (measured 27 Dec 2026: 60.8)
def exposures(folder='../exp'):
    J=[];F=[];L=[]
    for f in sorted(glob.glob(folder+'/*.csv')):
        a=np.genfromtxt(f,delimiter=',',skip_header=1,usecols=(0,1,2,3,4))
        if a.ndim<2: continue
        a=a[(a[:,1]<3)&(a[:,4]==1)];J.append(a[:,0]-2400000.5);F.append(a[:,2].astype(int));L.append(a[:,3])
    J=np.concatenate(J);F=np.concatenate(F);L=np.concatenate(L);i=np.argsort(J);return J[i],F[i],L[i]
class Star:
    def __init__(s,o,d,X,by):
        J,F,L=X;s.o=o;D=[z for z in d['det'] if z[1] in(1,2) and z[4]==1];s.oids=d['oids'];s.t=np.array([z[0] for z in D]);s.m=np.array([z[2] if z[3]==1 else 99. for z in D]);i=np.argsort(s.t);s.t,s.m=s.t[i],s.m[i];N=[z for z in d['non'] if z[1] in(1,2)];s.nt=np.array([z[0] for z in N]);s.nl=np.array([z[2] for z in N]);j=np.argsort(s.nt);s.nt,s.nl=s.nt[j],s.nl[j]
        s.kn=np.full(len(s.nt),np.inf)                   # a quiet night becomes known with the first later alert, if within 31 days
        if len(s.t) and len(s.nt): q=np.searchsorted(s.t,s.nt);g=q<len(s.t);a=s.t[np.minimum(q,len(s.t)-1)];g&=(a-s.nt<31);s.kn[g]=a[g]
        s.fs=[]
        if len(s.t):
            k=np.searchsorted(J,s.t);k0=np.clip(k,0,len(J)-1);k1=np.clip(k-1,0,len(J)-1);kk=np.where(abs(J[k0]-s.t)<abs(J[k1]-s.t),k0,k1);g=abs(J[kk]-s.t)<1.5e-4;s.ft=s.t[g];s.ff=F[kk[g]]
        else: s.ft=np.array([]);s.ff=np.array([],int)
        s.by=by;s.X=X
    def fields(s,T):
        f=s.ff[s.ft<T];c=collections.Counter(f.tolist());return tuple(sorted(x for x,v in c.items() if v>=3 and v>=.04*len(f)))
    def view(s,T,end=None):
        """what is known at T: limit, outbursts, nights; plus (for scoring the past) all deep nights"""
        b=(s.t<T)&(s.m<90)
        if b.sum()<8: return None
        thr=float(np.percentile(s.m[b],5)+1.5);fs=s.fields(T)
        if not fs: return None
        hi=s.t[b&(s.m<thr)];E=[[hi[0],hi[0]]]
        for t in hi[1:]:
            if t-E[-1][1]<10: E[-1][1]=t
            else: E.append([t,t])
        e=np.concatenate([s.by[f] for f in fs]);e=e[s.X[2][e]>thr+.3];deep=np.unique(s.X[0][e].astype(int))
        al=np.unique(s.t[s.t<T].astype(int));q=(s.kn<T)&(s.nl>thr);kd=np.unique(s.nt[q].astype(int));return dict(thr=thr,E=E,fs=fs,deep=deep,ob=np.unique(np.concatenate([deep[deep<int(T)-LAG],al,kd])).astype(int))
    def first(s,T,v,upto=1e9):
        """first new outburst from T on: bright alert, more than 10 days after the last bright one, with at least one deep picture without bright alert in between"""
        hi=s.t[(s.m<v['thr'])&(s.t<upto)];last=v['E'][-1][1];hd=np.unique(hi.astype(int))
        for t in hi[hi>=T]:
            if t-last>10:
                q=v['deep'][(v['deep']>int(last))&(v['deep']<int(t))]
                if len(np.setdiff1d(q,hd)): return t
            last=t
        return None
def fit(v,T):
    E,ob=v['E'],v['ob']
    if len(E)<4 or len(ob)<60: return None
    I=[]
    for a,b in zip(E[:-1],E[1:]): o=ob[(ob>=a[0])&(ob<=b[0])];I.append((b[0]-a[0],np.max(np.diff(np.concatenate([[a[0]],o,[b[0]]])))))
    c=np.array([i for i,g in I if g<max(8,.35*i)]);span=np.minimum(np.diff(ob),15).sum();rate=len(E)/max(span,1)
    if len(c)>=3: mu=np.median(np.log(c));s=1.4826*np.median(abs(np.log(c)-mu));n=len(c);s=sqrt((n*s*s+4*.45**2)/(n+4))
    else: mu=log(1/rate);s=.6
    return dict(rate=rate,mu=mu,s=max(s,.08),nc=len(c),last=E[-1][0],ob=ob)
def sim(f,T,H,n,rng,k=1.):
    last=f['last'];ob=f['ob'][f['ob']>last+3];t=np.full(n,last,float);w=np.ones(n);hit=np.zeros((len(H),n),bool);nx=np.full(n,np.nan)
    for _ in range(600):
        t=t+np.exp(rng.normal(f['mu'],f['s']*k,n))
        if len(ob): j=np.searchsorted(ob,t);seen=(j<len(ob))&(ob[np.minimum(j,len(ob)-1)]-t<3)&(t<T);w=np.where(seen,w*.05,w)
        for q,h in enumerate(H): hit[q]|=(t>=T)&(t<T+h)
        m=np.isnan(nx)&(t>=T);nx[m]=t[m]
        if (t>T+max(H)).all() and not np.isnan(nx).any(): break
    i=np.argsort(nx);c=np.cumsum(w[i])/w.sum();return [float((w*h).sum()/w.sum()) for h in hit],[float(nx[i][min(np.searchsorted(c,q),n-1)]) for q in(.1,.5,.9)]
MINOB={14:4,30:6}
def decided(deep,a,b,m,longest=None):
    a,b=int(a),int(b);n=deep[(deep>=a)&(deep<b)];return len(n)>=m and max(np.diff(np.concatenate([[a],n,[b]])))<=((b-a)*.5 if longest is None else longest)
def stars(only=None):
    X=exposures();by=collections.defaultdict(list)
    for k,f in enumerate(X[1]): by[f].append(k)
    by={f:np.array(v) for f,v in by.items()};R=[]
    for g in json.load(open('groups.json')):
        p=f"lc/{g['o']}.json"
        if os.path.exists(p): x=Star(g['o'],json.load(open(p)),X,by);x.g=g;R.append(x)
    return R,X
def feats(T,v,f,P,w,q): return [1-exp(-f['rate']*w),P[q],f['s'],f['mu'],f['nc'],(T-f['last'])/exp(f['mu']),int(T-f['ob'][-1])]
