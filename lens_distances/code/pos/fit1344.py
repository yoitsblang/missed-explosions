import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.optimize import least_squares
from scipy.signal import fftconvolve
h=fits.open('pos/j1344.fits')[0]; w=WCS(h.header).celestial; d=h.data.astype(float); print(d.shape)
A=(206.20297636310,62.01231669921); B=(206.20492944560,62.01149040766); q=[np.array([float(v) for v in w.all_world2pix(*p,0)]) for p in (A,B)]
cx,cy=(q[0]+q[1])/2; x0,y0=int(cx)-16,int(cy)-16; S=33; Y,X=np.mgrid[y0:y0+S,x0:x0+S].astype(float)
mof=lambda x,y,f,b: (lambda a:(1+((X-x)**2+(Y-y)**2)/a**2)**-b*(b-1)/np.pi/a**2)(f/2/np.sqrt(2**(1/b)-1))
def kern(f,b):
    n=12; yy,xx=np.mgrid[-n:n+1,-n:n+1]; a=f/2/np.sqrt(2**(1/b)-1); k=(1+(xx**2+yy**2)/a**2)**-b; return k/k.sum()
def dev(x,y,re,n=4):
    s=5; g=np.linspace(-.4,.4,s); o=0
    for i in g:
        for j in g: r=np.hypot(X+i-x,Y+j-y); o=o+np.exp(-7.67*((r/re)**.25-1))
    return o/s/s
def model(p,k,full=False):
    gx,gy,re,ox,oy,re2=p[:6]; f,b=p[6+2*k],p[7+2*k]; K=kern(f,b)
    M=[mof(q[0][0]+dx[k][0],q[0][1]+dx[k][1],f,b),mof(q[1][0]+dx[k][0],q[1][1]+dx[k][1],f,b),fftconvolve(dev(gx,gy,abs(re)+.1),K,'same'),fftconvolve(dev(ox,oy,abs(re2)+.1),K,'same'),np.ones_like(X)]
    I=d[k][y0:y0+S,x0:x0+S]; Mt=np.array([m.ravel() for m in M]).T; c,*_=np.linalg.lstsq(Mt,I.ravel(),rcond=None); return (I-(Mt@c).reshape(S,S))/sig[k],c
sig=[1.4826*np.median(abs(d[k]-np.median(d[k]))) for k in range(3)]; dx=[(0,0)]*3
g0=q[0]+.75*(q[1]-q[0]); o0=[float(v) for v in w.all_world2pix(206.2069421,62.0112098,0)]
f=lambda p:np.concatenate([model(p,k)[0].ravel() for k in range(3)])
P0=[g0[0],g0[1],3,o0[0],o0[1],2]+[1.4/.262,3,1.2/.262,3,1.1/.262,3]
r=least_squares(f,P0,bounds=([0,0,.1,0,0,.1]+[2.5,1.6]*3,[100,100,20,100,100,20]+[9,9]*3)); p=r.x
print('chi/n',2*r.cost/3/S/S,p.round(2)); C=np.linalg.pinv(r.jac.T@r.jac)
g=[float(v) for v in w.all_pix2world(p[0],p[1],0)]; c=np.cos(np.radians(62.012)); off=lambda a:((a[0]-g[0])*c*3600,(a[1]-g[1])*3600)
print('gal',g,'err "',np.sqrt(C[0,0])*.262,np.sqrt(C[1,1])*.262); print('A',off(A),'B',off(B)); 
AMP=[model(p,k)[1][2] for k in range(3)]; print('AMP',[round(float(-2.5*np.log10(a)),3) for a in AMP])
