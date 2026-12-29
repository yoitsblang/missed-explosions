# census of absorbing gas: common quasar model, narrow-line zero point, one speed for magnesium + (helium, hydrogen)
import os; os.environ['OPENBLAS_NUM_THREADS']='1'; os.environ['OMP_NUM_THREADS']='1'
import sys,glob,json,time,numpy as np; from scipy.ndimage import median_filter,uniform_filter1d; from scipy.signal import fftconvolve
C=299792.458; D=2.3e-4; L0=np.log(3600.); G0=np.log(2560.); M=3050; RG=G0+D*np.arange(M); DV=D*C     # rest grid 2560 to 5160 A
LINES=dict(Mg=((2796.35,1.),(2803.53,1.)),He=((3889.75,1.),(3188.67,.35)),H=((4862.68,1.),(4341.68,.5),(4102.89,.3)))
def load(tag):
    T,F,V=[],[],[]
    for f in sorted(glob.glob(f'sp/{tag}_*.npz')):
        d=np.load(f); T.append(d['T']);F.append(d['F']);V.append(d['V'])
    return np.concatenate(T),np.concatenate(F),np.concatenate(V)
def rest(F,V,z):        # whole-step shift to the rest frame; dz keeps the leftover below half a step
    n=len(F); f=np.zeros((n,M),'f4'); v=np.zeros((n,M),'f4'); X=np.exp(L0+D*np.arange(F.shape[1])); bad=((X>5565)&(X<5590))|((X>6295)&(X<6308))|((X>7592)&(X<7690))|((X>6865)&(X<6890)); V=V*~bad; zz=np.empty(n)
    for i in range(n):
        k=int(round((np.log(1+z[i])+G0-L0)/D)); zz[i]=np.exp(k*D+L0-G0)-1; a=max(0,-k); b=min(M,F.shape[1]-k)
        if b>a: f[i,a:b]=F[i,k+a:k+b]; v[i,a:b]=V[i,k+a:k+b]
    return f,v,zz
def smooth(x,s):
    h=np.arange(-int(4*s)-1,int(4*s)+2); g=np.exp(-.5*(h/s)**2); return fftconvolve(x,(g/g.sum())[None],mode='same',axes=1)
def model(f,v,K=12,it=14,sys_=.03):      # low-rank quasar model; points clearly below it are left out and the fit repeated
    s=np.array([np.median(a[b>0]) if (b>0).sum()>200 else np.nan for a,b in zip(f,v)]); ok=np.isfinite(s)&(s>0); s=np.where(ok,s,1); y=f/s[:,None]; w=v*s[:,None]**2; w=np.where(w>0,1/(1/np.maximum(w,1e-12)+sys_**2),0)*ok[:,None]; W=w.copy()
    rng=np.random.default_rng(1); mu=(y*w).sum(0)/np.maximum(w.sum(0),1e-9); P=np.vstack([mu,rng.normal(size=(K-1,M))*.1]); P[1:]=smooth(P[1:],15)
    I=np.eye(K)
    for t in range(it):
        A=np.empty((len(y),K))
        for i in range(len(y)): Q=P*W[i]; A[i]=np.linalg.solve(Q@P.T+.3*I,Q@y[i])
        r=y-A@P
        if t>=3:
            q=smooth(r*w,2)/np.sqrt(np.maximum(smooth(w,2),1e-9)/7.1); m=(q<-3.5); m=smooth(m.astype(float),4)>.08; W=np.where(m,0,w)
        AA=np.einsum('ij,ik->ijk',A,A).reshape(len(y),-1); H=(AA.T@W).T.reshape(M,K,K)+1e-3*I; B=(A.T@(W*y)).T; P=np.linalg.solve(H,B[:,:,None])[:,:,0].T
    for i in range(len(y)): Q=P*W[i]; A[i]=np.linalg.solve(Q@P.T+.3*I,Q@y[i])
    return y,w,A@P,W,ok,A
def zero(f,v,z):      # narrow [O III] 5008+4960, [O II] 3728, [Ne III] 3870: speed against the catalogue redshift
    lo=[(5008.24,1.),(4960.3,.33)]; res=[]; h=np.arange(-12,13)
    e=np.where(v>0,v,0); b=median_filter(f,size=(1,61)); r=(f-b)
    out=np.full((len(f),2),np.nan); tag=np.array(['']*len(f),'U5'); g=[np.exp(-.5*(h/s)**2) for s in (2.2,3.6)]
    for nm,ls in (('OIII',lo),('OII',[(3728.8,1.)]),('NeIII',[(3869.86,1.)])):
        best=np.zeros(len(f)); vb=np.full(len(f),np.nan)
        for gg in g:
            N=fftconvolve(r*e,gg[None],mode='same',axes=1); Q=fftconvolve(e,gg[None]**2,mode='same',axes=1); sh=np.arange(-29,30); S=np.zeros((len(f),59)); q=np.zeros((len(f),59))
            for l,a in ls:
                k=int(round((np.log(l)-G0)/D))+sh; k2=np.clip(k,0,M-1); u=(k<M); S+=a*N[:,k2]*u; q+=a*a*Q[:,k2]*u
            s=S/np.sqrt(np.maximum(q,1e-9)); s[q<=0]=0; j=s.argmax(1); m=s[np.arange(len(f)),j]
            jj=np.clip(j,1,57); c0,c1,c2=(s[np.arange(len(f)),jj+d] for d in(-1,0,1)); off=np.where(abs(c0-2*c1+c2)>1e-9,.5*(c0-c2)/(c0-2*c1+c2),0); u=m>best; best[u]=m[u]; vb[u]=((jj+np.clip(off,-1,1)-29)*DV)[u]
        u=(best>=6)&~(out[:,0]>=6); out[u,0]=best[u]; out[u,1]=vb[u]; tag[u]=nm
    return out,tag
WID=(3.1,6.2,12.3,18.5)     # sigma in steps: FWHM about 500, 1,000, 2,000, 3,000 km/s
def search(y,w,m,shift=0.,zoff=None,vmax=8000):
    r=y/np.maximum(m,.05)-1; iv=w*m**2; r=np.where(iv>0,r,0); n=len(y); J=int(vmax/DV); sh=np.arange(-J,J+1); O={}
    r=r-median_filter(r,size=(1,175))
    for s in WID:
        h=np.arange(-int(3.5*s)-1,int(3.5*s)+2); g=np.exp(-.5*(h/s)**2); N=fftconvolve(-r*iv,g[None],mode='same',axes=1); Q=np.maximum(fftconvolve(iv,g[None]**2,mode='same',axes=1),0); z=np.where(Q>0,N/np.sqrt(np.maximum(Q,1e-9)),0)
        sc=np.maximum(1,np.array([1.4826*np.median(abs(a[b>0])) if (b>0).any() else 1 for a,b in zip(z,Q)]))[:,None]
        for nm,ls in LINES.items():
            S=np.zeros((n,len(sh))); q=S.copy()
            for l,a in ls:
                l2=l if nm=='Mg' else l*(1+shift); k=int(round((np.log(l2)-G0)/D))+sh[None,:]+(np.zeros((n,1),int) if zoff is None else np.round(zoff/DV).astype(int)[:,None]); u=(k>=0)&(k<M); k2=np.clip(k,0,M-1); i=np.arange(n)[:,None]; S+=a*N[i,k2]*u; q+=a*a*Q[i,k2]*u
            O[nm,s]=np.where(q>0,S/np.sqrt(np.maximum(q,1e-9)),0)/sc
    return sh*DV,O
def pick(vs,O):     # best common speed and width: both parts at 5 or more, by the smaller of the two
    n=len(O['Mg',WID[0]]); B=np.zeros(n); R=np.zeros((n,5))
    for s in WID:
        a=O['Mg',s]; he,hy=O['He',s],O['H',s]; b=np.sqrt(np.maximum(he,0)**2+np.maximum(hy,0)**2); q=np.minimum(a,b); j=q.argmax(1); i=np.arange(n); u=q[i,j]>B; B[u]=q[i,j][u]; R[u]=np.stack([vs[j],np.full(n,s*DV*2.355),a[i,j],he[i,j],hy[i,j]],1)[u]
    return B,R
