import numpy as np
from scipy.ndimage import shift, map_coordinates, gaussian_filter
from scipy.optimize import minimize
out={}
for b in ('f555w','f814w'):
    c=np.load(f'hst_{b}.npy'); sky=np.median(c[:, :25]); c=c-sky
    yy,xx=np.mgrid[:c.shape[0],:c.shape[1]]
    def cen(x0,y0):
        for _ in range(8):
            w=np.exp(-((xx-x0)**2+(yy-y0)**2)/(2*1.2**2))*c; x0,y0=(w*xx).sum()/w.sum(),(w*yy).sum()/w.sum()
        return x0,y0
    B=cen(58,57); A=cen(70,117); v=(A[0]-B[0],A[1]-B[1]); print(b,'B',np.round(B,2),'A',np.round(A,2),'vec "',np.round(np.array(v)*.1,3))
    r=lambda p:np.hypot(xx-p[0],yy-p[1])
    fA=c[r(A)<8].sum(); fB=c[r(B)<4].sum()/(c[r(A)<4].sum()/fA)
    # subtract scaled, shifted A from B: residual = galaxy
    n=22; gy,gx=np.mgrid[-n:n+1,-n:n+1]; near=np.hypot(gx,gy)<4
    pb=map_coordinates(c,[B[1]+gy,B[0]+gx],order=3)
    def cost(q): 
        pa=map_coordinates(c,[A[1]+gy+q[1],A[0]+gx+q[0]],order=3); m=(np.hypot(gx,gy)<2.5)
        s=(pa[m]*pb[m]).sum()/(pa[m]**2).sum(); return ((pb-s*pa)[m]**2).sum()
    q=minimize(cost,[0,0],method='Nelder-Mead').x; pa=map_coordinates(c,[A[1]+gy+q[1],A[0]+gx+q[0]],order=3)
    m=np.hypot(gx,gy)<2.0; s=(pa[m]*pb[m]).sum()/(pa[m]**2).sum(); res=pb-s*pa
    print(' flux ratio B/A',round(s,3),'galaxy peak at',np.array(np.unravel_index(np.argmax(np.where((gy>5),res,0)),res.shape))-n,'(dy,dx pix; expected 10,-2)')
    # galaxy model: power-law profile around G1 measured at PA away from B core
    g=(-1.8,10.3); rg=np.hypot(gx-g[0],gy-g[1]); far=(np.hypot(gx,gy)>5)&(np.hypot(gx+0,gy-0)<21)
    R=[(a,np.median(res[(rg>=a-.7)&(rg<a+.7)&far])) for a in (2,3,4,5,6,8,10,12)]; print(' galaxy per pixel / flux of B:',[(a/10,'%.1e'%(v/ (s*fA))) for a,v in R])
    aa=np.array([x[0] for x in R[1:]]);vv=np.maximum([x[1] for x in R[1:]],1e-9); k=np.polyfit(np.log(aa),np.log(vv),1); print(' slope',round(k[0],2))
    gal=lambda X,Y: np.exp(np.polyval(k,np.log(np.maximum(np.hypot(X-g[0],Y-g[1]),1.))))/(s*fA)   # per HST pixel(0.1")^2, relative to B
    # Gaia window: 12 px of 58.9 mas along scan, 2.12" across. LSF sigma ~ 0.045-0.06"
    for sig in (.045,.06):
        al=(np.arange(12)-5.5)*.0589; ac=np.arange(-1.03,1.04,.05); D=[];TT=np.radians(np.arange(0,360,7.5))
        for t in TT:
            e=np.array([np.sin(t),np.cos(t)]); nn=np.array([np.cos(t),-np.sin(t)])
            sub=(np.arange(5)-2)*.0589/5
            bg=np.array([sum(gal((-(a+u)*e[0]-ac*nn[0])*10,((a+u)*e[1]+ac*nn[1])*10).sum() for u in sub)*(.0589/5/.1)*(.05/.1) for a in al])
            phi=np.exp(-al**2/2/sig**2); phi/=phi.sum(); dphi=al/sig**2*phi
            M=np.c_[phi,dphi,np.ones(12)]; W=1/(phi+.002)   # photon weights
            p=np.linalg.solve(M.T@(M*W[:,None]),M.T@(W*bg)); D.append(p[1]*1e3)
        J=np.c_[np.sin(TT),np.cos(TT)]; sol=np.linalg.lstsq(J,np.array(D),rcond=None)[0]
        print(f'  sigma {sig}: pull of B = {sol[0]:+.3f} E, {sol[1]:+.3f} N mas; light of galaxy in window / B = {bg.sum():.3f}')
