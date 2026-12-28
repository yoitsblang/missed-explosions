import numpy as np,sys,time
from hand import score
r=np.random.default_rng(int(sys.argv[1])); n=int(sys.argv[2]); N=128; c=(N-1)/2; Y,X=np.mgrid[:N,:N]-c; O=[]; t=time.time()
for i in range(n):
    s=r.choice([-1,1]); pa,q=r.uniform(0,np.pi),r.uniform(.4,1); xr=X*np.cos(pa)+Y*np.sin(pa); yr=(-X*np.sin(pa)+Y*np.cos(pa))/q; R=np.hypot(xr,yr)+.5; T=np.arctan2(yr,xr); h=r.uniform(9,14); m=r.choice([1,2,2,2,3,4]); p=np.radians(r.uniform(10,35)); A=r.uniform(.25,.9)
    g=np.exp(-R/h)*(1+A*np.cos(m*T-s*m*np.log(R)/np.tan(p)+r.uniform(0,6.28)))+2*np.exp(-(R/3)**2)
    for _ in range(r.poisson(3)): bx,by=r.uniform(-45,45,2); g+=r.uniform(.05,.6)*np.exp(-((X-bx)**2+(Y-by)**2)/2/r.uniform(1.5,4)**2)
    im=np.arcsinh(6*(g+r.normal(0,r.uniform(.01,.05),g.shape))); im=np.clip(255*(im-im.min())/(im.max()-im.min()),0,255).astype('uint8')
    a=score(im); b=score(im[:,::-1]); O.append((s,a[0],b[0],a[1],A))
O=np.array(O); print('time per galaxy ms',round(1000*(time.time()-t)/n/2,1),' mirror sum max',abs(O[:,1]+O[:,2]).max().round(4),'95%',np.percentile(abs(O[:,1]+O[:,2]),95).round(5))
sg=np.sign((O[:,0]*O[:,1]).mean())
for lim in(0,.1,.2,.3,.5): k=abs(O[:,1])>lim; print('limit',lim,'kept',k.mean().round(2),'right',(sg*O[k,0]*O[k,1]>0).mean().round(3))
