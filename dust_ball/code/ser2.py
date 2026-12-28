# size and brightness of a diffuse glow: Sersic fit to masked pixels. ser.py <pre> <R0 start"> (wide fits A9w_*, .262"/px)
import sys,numpy as np; from astropy.io import fits
pre=sys.argv[1]; ZP=dict(g=21.35,r=21.64,i=21.54,z=21.52); A=dict(g=3.237,r=2.176,i=1.595,z=1.217); EB=float(sys.argv[2])
I={b:fits.getdata(f'{pre}_{b}.fits').astype(float) for b in 'griz'}; n=I['g'].shape[0]; ps=.1019*3600/n
def rb(d,f=4): m=n//f*f; return np.nanmedian(d[:m,:m].reshape(m//f,f,m//f,f).transpose(0,2,1,3).reshape(m//f,m//f,-1),2)
M=np.zeros((n,n),bool)
for b in 'riz':
    d=I[b]; m=np.nanmedian(d); s=1.48*np.nanmedian(abs(d-m)); k=np.nan_to_num(d,nan=9)>m+3*s; M|=k
for _ in range(4): M=M|np.roll(M,1,0)|np.roll(M,-1,0)|np.roll(M,1,1)|np.roll(M,-1,1)
y,x=np.mgrid[:n,:n]*ps*1.; c=(n-1)/2*ps; x=x-c; y=y-c
# coordinate-descent least squares on binned masked means
f=6; m=n//f*f; g=lambda a:a[:m,:m].reshape(m//f,f,m//f,f).transpose(0,2,1,3).reshape(m//f,m//f,-1)
W=(~M).astype(float); wn=g(W).sum(2); ok=wn>6
D={b:np.where(ok,(g(np.nan_to_num(I[b])*W).sum(2)/np.maximum(wn,1)),np.nan) for b in I}; X=g(x).mean(2); Y=g(y).mean(2); near=np.hypot(X,Y)<120
sig={b:1.48*np.nanmedian(abs(D[b][ok&(np.hypot(X,Y)>70)&near]-np.nanmedian(D[b][ok&(np.hypot(X,Y)>70)&near]))) for b in D}
def model(p,b,ret=False):
    x0,y0,re,ns,q,pa=p; dx,dy=X-x0,Y-y0; u=dx*np.cos(pa)+dy*np.sin(pa); v=(-dx*np.sin(pa)+dy*np.cos(pa))/q; r=np.hypot(u,v); bn=2*ns-1/3+.009876/ns; S=np.exp(-bn*((r/re)**(1/ns)-1)); k=ok&near&np.isfinite(D[b])
    G=np.stack([S[k],np.ones(k.sum()),X[k],Y[k]],1); 
    w=np.ones(k.sum())
    for _ in range(6): c_,*_=np.linalg.lstsq(G*w[:,None],D[b][k]*w,rcond=None); res=(D[b][k]-G@c_)/sig[b]; w=1/np.sqrt(1+(res/2)**2)
    return (np.minimum(res**2,9)).sum(),c_[0]
def tot(p): return sum(model(p,b)[0] for b in 'gri')
rng=np.random.default_rng(1); best=None
for s in range(6):
    p=np.array([rng.normal(0,3),rng.normal(0,3),rng.uniform(6,18),rng.uniform(.5,1.2),rng.uniform(.75,1),rng.uniform(0,np.pi)]); st=np.array([3,3,5,.2,.08,.4]); l=tot(p)
    for it in range(260):
        t=p+rng.normal(0,1,6)*st*(1 if it<120 else .25)*(rng.random(6)<.5); 
        if not(4<t[2]<80 and .25<t[3]<4 and .3<t[4]<=1): continue
        k=tot(t)
        if k<l: p,l=t,k
    if best is None or l<best[1]: best=(p,l)
    print('  start',s,np.round(p,2),round(l,1))
p,l=best; x0,y0,re,ns,q,pa=p; bn=2*ns-1/3+.009876/ns
from math import gamma,pi
print('r_eff %.1f" (circular %.1f") n %.2f axis ratio %.2f offset %.1f %.1f'%(re,re*q**.5,ns,q,x0,y0)); out={}
for b in 'griz':
    a=model(p,b)[1]; F=a/ps**2*2*pi*re**2*q*ns*np.exp(bn)*bn**(-2*ns)*gamma(2*ns); m=ZP[b]-2.5*np.log10(F); mu0=ZP[b]-2.5*np.log10(a*np.exp(bn)/ps**2); out[b]=m-A[b]*EB*.86; print(b,'total %.2f, without dust %.2f; centre %.2f mag/sq", without dust %.2f'%(m,out[b],mu0,mu0-A[b]*EB*.86))
print('without dust: g-r %.2f r-i %.2f i-z %.2f'%(out['g']-out['r'],out['r']-out['i'],out['i']-out['z']))
r0=out['r']; [print('at %.1f Mpc: M_r %.1f, r_eff %.2f kpc'%(D_,r0-25-5*np.log10(D_),re*q**.5*D_*4.848e-3)) for D_ in(2,4,8,15,30,60)]
