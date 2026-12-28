# handedness of a spiral from one grey picture. score(im) -> (H, strength, asym) ; score(mirror) = (-H, ...)
# method: centre + second moments -> undo the tilt (symmetric square-root map, no hand of its own) -> unroll in ln r, angle -> 2-D Fourier; left- against right-winding waves
import numpy as np
from scipy.ndimage import map_coordinates,gaussian_filter
NR,NT=64,128
def shape(im):
    h,w=im.shape; n=min(h,w); c=(n-1)/2; y,x=np.mgrid[:h,:w].astype(float); y-=(h-1)/2; x-=(w-1)/2; b=im.astype(float); edge=np.r_[b[:3].ravel(),b[-3:].ravel(),b[:,:3].ravel(),b[:,-3:].ravel()]; bg=np.median(edge); s=1.4826*np.median(abs(edge-bg))+1e-6
    f=gaussian_filter(b-bg,1.0); return x,y,f,s,c,n
def moments(f,x,y,s,c):
    # iterated elliptical window, symmetric under mirroring
    x0=y0=0.; Q=np.diag([(c/2.5)**2]*2).astype(float)
    for _ in range(12):
        Qi=np.linalg.inv(Q); dx,dy=x-x0,y-y0; r2=Qi[0,0]*dx*dx+2*Qi[0,1]*dx*dy+Qi[1,1]*dy*dy; w=np.exp(-r2/4)*np.clip(f,0,None); W=w.sum()+1e-9
        x0+=.5*(w*dx).sum()/W; y0+=.5*(w*dy).sum()/W; x0,y0=np.clip([x0,y0],-c*.12,c*.12)
        M=np.array([[(w*dx*dx).sum(),(w*dx*dy).sum()],[(w*dx*dy).sum(),(w*dy*dy).sum()]])/W; q=np.linalg.inv(np.linalg.inv(M)-np.linalg.inv(2*Q)*1.0) if np.all(np.linalg.eigvalsh(np.linalg.inv(M)-np.linalg.inv(2*Q))>0) else M*1.5
        e=np.linalg.eigvalsh(q); 
        if e[0]<=0 or e[1]>(c*.6)**2: q=q*min(1,(c*.6)**2/e[1])
        Q=.5*Q+.5*q
    return x0,y0,Q
def score(im,full=False):
    x,y,f,s,c,n=shape(im); x0,y0,Q=moments(f,x,y,s,c); e,V=np.linalg.eigh(Q); a=e[1]**.5; ba=max((e[0]/e[1])**.5,.25)
    A=V@np.diag([ba,1.])@V.T    # circle -> tilted ellipse, symmetric matrix
    rmax=min(2.6*a,c*.98); rmin=max(.35*a,2.5)
    if rmax<rmin*2.2: return (0.,0.,ba,a)
    lr=np.linspace(np.log(rmin),np.log(rmax),NR); th=np.arange(NT)*2*np.pi/NT; R,T=np.meshgrid(np.exp(lr),th,indexing='ij'); X=R*np.cos(T); Y=R*np.sin(T)
    px=A[0,0]*X+A[0,1]*Y+x0+(im.shape[1]-1)/2; py=A[1,0]*X+A[1,1]*Y+y0+(im.shape[0]-1)/2; P=map_coordinates(f,[py,px],order=1,mode='nearest')
    m=np.median(P,1,keepdims=True); d=np.percentile(P,84,axis=1,keepdims=True)-np.percentile(P,16,axis=1,keepdims=True); U=np.clip((P-m)/(d+2*s+1e-6),-2,3); U-=U.mean(1,keepdims=True)
    w=np.hanning(NR+2)[1:-1,None]; F=np.fft.fft2(U*w,s=(256,NT)); S=abs(F)**2; k=2*np.pi*np.fft.fftfreq(256,d=lr[1]-lr[0])
    L=Rr=0.; tot=0.
    for mm in range(1,7):
        tp=mm/np.maximum(abs(k),1e-9); ok=(tp>np.tan(np.radians(8)))&(tp<np.tan(np.radians(50))); L+=S[ok&(k>0),mm].sum(); Rr+=S[ok&(k<0),mm].sum(); tot+=S[:,mm].sum()
    H=(L-Rr)/(L+Rr+1e-9); st=(L+Rr)/(tot+1e-9)
    return (H,st,ba,a,U) if full else (H,st,ba,a)
