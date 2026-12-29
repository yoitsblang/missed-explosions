# DARK GLOW, main measurement. For each colour k: I_k = const + mix of all other colours (without k-1,k,k+1) + smooth terms of the sunlit-dust geometry + A*D/D0.
# D = dark matter column of a halo centred at c. A in MJy/sr at D0=2.5e22 GeV/cm2. Errors: leave out one of ~150 sky patches (14.7 deg) at a time.
import sys,numpy as np; from ld import *; from hpx import ecl
D0=2.5e22; TRUE=(0.,0.)
def sep(a,b): a,b=np.radians(a),np.radians(b); return np.degrees(np.arccos(np.clip(np.sin(a[1])*np.sin(b[1])+np.cos(a[1])*np.cos(b[1])*np.cos(a[0]-b[0]),-1,1)))
def _eclrot():     # false centres at the same height above the zodiac as the true one, other direction
    from hpx import gal; ra=np.radians(np.linspace(0,360,1441)[:-1]); 
    from ld import nest2ang
    r,d=nest2ang(64,np.arange(12*4096)); l,b=gal(r,d); lo,be=ecl(r,d); i=np.argmin([sep((a,c),TRUE) for a,c in zip(l,b)]); L0,B0=lo[i],be[i]; out=[]
    for dl in range(75,286,15):
        j=np.argmin((abs((lo-L0-dl+180)%360-180)*np.cos(np.radians(B0)))**2+(be-B0)**2); out.append((float(l[j]),float(b[j])))
    return out
FG=[(float(a),0.) for a in range(75,286,15)]; FE=_eclrot(); FALSE=FG+FE
def prep(d):
    b=np.radians(d['be']); lo=np.radians(d['lo']); T=np.c_[np.sin(b),abs(np.sin(b)),np.sin(b)**2,np.cos(b)*np.cos(lo),np.cos(b)*np.sin(lo),np.cos(b)**2*np.cos(2*lo),np.cos(b)**2*np.sin(2*lo),np.sin(b)*np.cos(b)*np.cos(lo),np.sin(b)*np.cos(b)*np.sin(lo)]
    return T
def run(d,cents,unblind=False,ks=OK,gap=1,add=None,extra=None):
    if not unblind: assert all(sep(c,TRUE)>60 for c in cents),'true halo is sealed'
    I=d['I'] if add is None else d['I']+add; N=len(I); X=I[:,OK]; m=np.median(X,0); s=1.4826*np.median(abs(X-m),0); X=(X-m)/s; T=prep(d); T=(T-T.mean(0))/T.std(0); T=np.c_[np.ones(N),T]
    if extra is not None: T=np.c_[T,extra]
    H=np.stack([D(d['l'],d['b'],*c)/D0 for c in cents],1); Hm=H.mean(0); H=H-Hm; nc=len(cents); pt=np.unique(d['n']//64,return_inverse=True)[1]; P=pt.max()+1; o=np.argsort(pt,kind='stable'); e=np.r_[0,np.cumsum(np.bincount(pt))]
    X,T,H,I=X[o],T[o],H[o],I[o]; A=np.zeros((len(ks),nc)); J=A.copy(); S=np.zeros(len(ks)); V=A.copy()
    for q,k in enumerate(ks):
        use=np.nonzero(abs(OK-k)>gap)[0]; M=np.c_[T,X[:,use]]; p=M.shape[1]; y=I[:,k]; sc=1.4826*np.median(abs(y-np.median(y))); y=(y-np.median(y))/sc; w=np.ones(N); R=np.eye(p)*1e-9*N
        for _ in range(5):
            Mw=M*w[:,None]; c=np.linalg.solve(M.T@Mw+R,Mw.T@y); r=y-M@c; sd=1.4826*np.median(abs(r)); a=abs(r)/sd; w=np.where(a<2,1,2/np.maximum(a,1e-9))*(a<7)
        Z=np.c_[M,H,y]; Zw=Z*w[:,None]; G=np.stack([Z[e[i]:e[i+1]].T@Zw[e[i]:e[i+1]] for i in range(P)]); Gs=G.sum(0)
        def est(F):   # one halo at a time, everything else fitted along
            K=np.linalg.solve(F[...,:p,:p]+R,F[...,:p,p:]); C=F[...,p:,p:]-np.swapaxes(F[...,:p,p:],-1,-2)@K; i=np.arange(nc); return C[...,i,nc]/C[...,i,i],C[...,i,i]
        a0,v=est(Gs); aj,_=est(Gs-G); A[q]=a0*sc; J[q]=np.sqrt((P-1)/P*((aj-aj.mean(0))**2).sum(0))*sc; S[q]=sd*sc; V[q]=v/(H**2*w[:,None]).sum(0)
    return A,J,S,V
if __name__=='__main__':
    d=load(20); print('tiles',len(d['n'])); A,J,S,V=run(d,FALSE); z=A/J; b=DET[OK]
    for q in range(1,7): s=b==q; print('detector',q,'%.2f-%.2f um'%(LAM[OK][s][0],LAM[OK][s][-1]),'left-over per tile %.1e'%np.median(S[s]),'error %.1e'%np.median(J[s]),'false halos |A| %.1e'%np.median(abs(A[s])),'z spread %.2f'%(1.4826*np.median(abs(z[s]))),'max|z| %.1f'%abs(z[s]).max(),'halo not hidden %.2f'%np.median(V[s]))
    print('all: z spread',z.std(),'95%% %.2f 99%% %.2f max %.2f'%(*np.percentile(abs(z),[95,99]),abs(z).max()),' galactic family %.2f ecliptic family %.2f'%(z[:,:15].std(),z[:,15:].std()))
