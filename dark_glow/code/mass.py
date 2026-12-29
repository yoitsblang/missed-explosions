# the final form: a sharp line at any wavelength x (4 test colours per channel), seen through the instrument's colour response, with the sky shape of a halo centred at c.
import numpy as np; from math import erf; from fit import *; from halo import *
W0=np.array([[float(r[5]),float(r[6])] for r in SP]); BWd=np.array([float(r[9]) for r in SP])
_e=np.vectorize(erf)
def resp(x):   # share of the line's full channel strength (line intensity / bandwidth) that lands in each channel: Gaussian response of equal area, averaged over the pixels of the channel
    s=BWd/np.sqrt(2*np.pi); a,b=W0[:,0],W0[:,1]; f=np.sqrt(2*np.pi)*s/(b-a)*.5*(_e((b-x)/s/2**.5)-_e((a-x)/s/2**.5)); f[[50,51]]=0; return np.where(f>1e-4,f,0)
XG=np.concatenate([LAM[k]+(W0[k,1]-W0[k,0])*np.array([-.375,-.125,.125,.375]) for k in OK]); KG=np.repeat(OK,4)
def unit(x):   # MJy/sr in a full channel for g=1e-11 GeV^-1 and D0 (channel width = local bandwidth)
    k=OK[np.argmin(abs(LAM[OK]-x))]; return peak(1e-11,x,x/BWd[k])*D0
KNOWN=[(1.083,'He'),(.84,'He leak / air'),(1.25,'He leak'),(1.49,'He leak'),(.78,'air'),(.93,'air'),(1.13,'air'),(1.81,'air'),(2.63,'air'),(2.75,'air'),(4.03,'air'),(4.64,'air'),(1.282,'H Pa-beta'),(1.875,'H Pa-alpha'),(2.166,'H Br-gamma'),(2.626,'H Br-beta'),(4.052,'H Br-alpha'),(1.644,'iron'),(2.122,'H2'),(3.29,'dust glow (PAH)'),(3.4,'dust glow (PAH side band)')]
def near(x): return [n for l,n in KNOWN if abs(x-l)<1.6*BWd[OK[np.argmin(abs(LAM[OK]-x))]]]
def runx(d,cents,S,xs=XG,unblind=False,inj=None,clip=True,extra=None):
    # returns A (line strength at D0, MJy/sr per full channel) and J. inj=(centre, function x->strength)
    if not unblind: assert all(sep(c,TRUE)>60 for c in cents),'true halo is sealed'
    I0=d['I']; N=len(I0); T=prep(d); T=np.c_[np.ones(N),(T-T.mean(0))/T.std(0)]
    if extra is not None: T=np.c_[T,extra]
    H=np.stack([D(d['l'],d['b'],*c)/D0 for c in cents],1); H=H-H.mean(0); nc=len(cents); pt=np.unique(d['n']//64,return_inverse=True)[1]; P=pt.max()+1; o=np.argsort(pt,kind='stable'); e=np.r_[0,np.cumsum(np.bincount(pt))]; T,H=T[o],H[o]
    A=np.zeros((len(xs),nc)); J=A.copy(); s2=np.full(102,np.inf); s2[OK]=S**2
    if inj is not None: hi=D(d['l'],d['b'],*inj[0])/D0
    for q,x in enumerate(xs):
        f=resp(x); I=I0 if inj is None else I0+np.outer(hi,f*inj[1](x)); I=I[o]; tg=f>.03; u=np.where(tg,f/s2,0); u/=(u*f).sum(); near1=np.zeros(102,bool); ti=np.nonzero(tg)[0]; near1[max(ti.min()-1,0):ti.max()+2]=True; near1|=f>.002
        use=[k for k in OK if not near1[k]]; X=I[:,use]; m=np.median(X,0); X=(X-m)/(1.4826*np.median(abs(X-m),0)); M=np.c_[T,X]; p=M.shape[1]; y=I[:,ti]@u[ti]; sc=1.4826*np.median(abs(y-np.median(y))); y=(y-np.median(y))/sc; w=np.ones(N); R=np.eye(p)*1e-9*N
        for _ in range(5 if clip else 0):
            Mw=M*w[:,None]; c=np.linalg.solve(M.T@Mw+R,Mw.T@y); r=y-M@c; sd=1.4826*np.median(abs(r)); a=abs(r)/sd; w=np.where(a<2,1,2/np.maximum(a,1e-9))*(a<7)
        fr=(a<2).sum()/w.sum() if clip else 1.   # tiles beyond 2 sigma have a capped pull: they do not answer to a signal
        Z=np.c_[M,H,y]; Zw=Z*w[:,None]; G=np.stack([Z[e[i]:e[i+1]].T@Zw[e[i]:e[i+1]] for i in range(P)]); Gs=G.sum(0)
        def est(F): K=np.linalg.solve(F[...,:p,:p]+R,F[...,:p,p:]); C=F[...,p:,p:]-np.swapaxes(F[...,:p,p:],-1,-2)@K; i=np.arange(nc); return C[...,i,nc]/C[...,i,i]
        a0=est(Gs); aj=est(Gs-G); A[q]=a0*sc/fr; J[q]=np.sqrt((P-1)/P*((aj-aj.mean(0))**2).sum(0))*sc/fr
    return A,J
def glim(A,J,infl,xs=XG): # 95 % one-sided, never better than the noise alone allows
    u=np.array([unit(x) for x in xs]); return 1e-11*np.sqrt((np.maximum(A,0)+1.645*J*infl)/u[:,None])
if __name__=='__main__':
    import time; d=load(20); print('tiles',len(d['n'])); t=time.time(); _,_,S,_=run(d,FALSE[:1]); xs=XG[1::8]; A,J=runx(d,FALSE,S,xs); print('time',round(time.time()-t)); z=A/J; print('response at centre and edge',[round(v,2) for v in resp(LAM[60]) if v>0],[round(v,2) for v in resp(W0[60,1]) if v>0]); print('z spread %.2f  95%% %.2f max %.2f'%(z.std(),np.percentile(abs(z),95),abs(z).max()))
    for g in (1e-11,2e-11,4e-11):
        B,JB=runx(d,FALSE,S,xs,inj=((120.,0.),lambda x:unit(x)*(g/1e-11)**2)); i=FALSE.index((120.,0.)); got=(B-A)[:,i]/np.array([unit(x)*(g/1e-11)**2 for x in xs]); print('planted glow g=%.0e: comes back at %.2f (middle), 10-90%%: %.2f to %.2f ; seen at z (median) %.1f'%(g,np.median(got),*np.percentile(got,[10,90]),np.median((B/JB)[:,i])))
    G=glim(A,J,max(1,z.std()),xs); print('limit with false halos (median over centres):'); 
    for x,r in zip(xs,np.median(G,1)): print('%.3f um m=%.2f eV g<%.1e %s'%(x,2.4797/x,r,near(x) or ''),end=' | ')
