# all elements at the same time: every line gets the shape that C IV shows in this wind, only the strength is free
from ions2 import *
LL=dict(OVI=1033.8,SIV=1070.0,PV=1121.0,CIII=1175.7,Lya=1215.67,NV=1240.15,CII=1335.3,SiIV=1396.76); NL=list(LL); HB=22
def fit1(i,t,cor):
    n=pos[i]; q,e,u,m,lam=PCx[i]; o=int(t[6])+WD[int(t[5])]//2; j=np.arange(o-HB,o+HB+1); 
    if j[0]<0 or j[-1]>=M or u[j].mean()<.8: return None
    y=np.where(u[j],q[j],np.nan); y=np.interp(np.arange(len(j)),np.where(np.isfinite(y))[0],y[np.isfinite(y)]); y=np.convolve(np.pad(y,1,'edge'),[.25,.5,.25],'valid')
    w=WD[int(t[5])]; core=abs(np.arange(-HB,HB+1))<=w//2+5; base=np.median(y[~core]) if (~core).sum()>5 else 0; p=np.where(core,y-base,0.); p[p*np.sign(t[7])<0]=0
    F=1/CNx[i] if cor else np.ones(M); A=np.zeros((M,len(NL))); vis=[]
    for a,nm in enumerate(NL):
        s=int(round(np.log(LL[nm]/LN['CIV'])/db)); jj=j+s; k=(jj>=0)&(jj<M); A[jj[k],a]=p[k]; cc=jj[core]; cc=cc[(cc>=0)&(cc<M)]; vis.append(len(cc)>=.8*core.sum() and u[cc].mean()>.8 and (e[cc]<.3).mean()>.7)
    A*=F[:,None]; r=np.exp(-np.arctanh(t[-1])); hi=min(o-HB,int((np.log(1262*(1+DD['Z'][i]))-L0)/db) if False else o-HB); use=u&(e<.4); use[hi:]=False; x=np.arange(M)/M; P=np.vander(x,4)
    G_=np.c_[A,P]; W_=np.where(use,1/np.hypot(e,.045),0); K=[a for a in range(len(NL)) if vis[a]]; cols=K+list(range(len(NL),len(NL)+4)); 
    if len(K)<3 or use.sum()<80: return None
    X=G_[:,cols]*W_[:,None]; yy=q*W_; H_=X.T@X+1e-9*np.eye(len(cols)); c=np.linalg.solve(H_,X.T@yy); res=(yy-X@c)[use]; rob=np.where(abs(res)<3,1,3/abs(res)); Xr=X[use]*rob[:,None]; H_=Xr.T@Xr+1e-9*np.eye(len(cols)); c=np.linalg.solve(H_,Xr.T@(yy[use]*rob)); cov=np.linalg.inv(H_)
    out=np.full((len(NL),2),np.nan)
    for z,a in enumerate(K): out[a]=(c[z],np.sqrt(cov[z,z]))
    return out
def run(Wx,label,sel,bins):
    global PCx,CNx; PCx={};CNx={}
    for i in Wx: n=pos[i]; PCx[i]=prep(i,Q[n],E_[n],U[n],C[g[n]]); CNx[i]=cont(n,PCx[i][4],PCx[i][2])
    rng=np.random.default_rng(5); out={}
    for cor in (0,1):
        R={i:fit1(i,(*t[:8],b),cor) for i,(t,b) in Wx.items()}
        for lo,hi in bins:
            D_=np.array([R[i] for i,(t,b) in Wx.items() if lo<=b<hi and sel(i) and R[i] is not None]); 
            if len(D_)<5: continue
            s=[]
            for a,nm in enumerate(NL):
                v,er=D_[:,a,0],D_[:,a,1]; k=np.isfinite(v)&(er<1.2)
                if k.sum()<4: s.append(f"{nm} --"); continue
                wt=1/(er[k]**2+.35**2); f=lambda j:(lambda vv,ww:np.sum(np.clip(vv,-2,4)*ww)/ww.sum())(v[k][j],wt[j]); val=f(np.arange(k.sum())); sd=np.std([f(rng.integers(0,k.sum(),k.sum())) for _ in range(300)]); s.append(f"{nm} {val:+.2f}±{sd:.2f}({k.sum()})"); out[(label,cor,lo,nm)]=(val,sd,k.sum())
            print(label,'corr' if cor else 'raw ',f"{lo:.3f}-{hi:.3f} n={len(D_):3d} "+' '.join(s))
    return out
if __name__=='__main__':
    T=np.load('joint4.npz')['T']; J={}
    for t in sorted(T[(T[:,11]==0)&(T[:,4]>=5)],key=lambda t:-t[4]):
        i=int(t[0])
        if i in J: continue
        if i in busy and t[4]<7: continue
        J[i]=((t[0],t[1],t[2],t[3],t[4],t[5],t[6],t[7]),t[10])
    CV={i:((t[0],t[1],t[2],t[3],t[4],t[5],t[6],t[7]),b) for i,(t,b) in civ_only().items()}
    O={}; O.update(run(CV,'C IV alone',lambda i:True,((.012,.03),(.03,.05),(.05,.075),(.075,.1)))); print()
    O.update(run(J,'C IV + N V',lambda i:True,((.06,.08),(.08,.1),(.1,.125),(.125,.2),(.1,.2))))
    np.save('fit.npy',O,allow_pickle=True)
