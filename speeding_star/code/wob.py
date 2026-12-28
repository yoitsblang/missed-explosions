import numpy as np
from math import erf
x=np.array([2015.27,2016.46,2017.71,2018.76,2019.64,2021.11,2023.12,2025.11])-2019; y=np.array([1.94,-.02,-.66,.11,-.90,-2.26,.30,2.29]); s=np.array([.47,.61,.19,.22,.16,1.2,.83,.52])
def best(k,mask=np.ones(8,bool)):
    X=np.vander(x[mask],k+1); b=(-1e9,)
    for j in np.linspace(0,3,301):
        w=1/(s[mask]**2+j*j); q=np.linalg.solve((X*w[:,None]).T@X,(X*w[:,None]).T@y[mask]); r=y[mask]-X@q; L=-.5*(r*r*w).sum()+.5*np.log(w).sum()
        if L>b[0]: b=(L,j,q,np.sqrt(np.linalg.inv((X*w[:,None]).T@X)[0,0]),(r*r/s[mask]**2).sum())
    return b
a,b=best(1),best(2); print('no wobble allowed: line chi2',*[round(float(v),1) for v in [min(((y-np.polyval(np.polyfit(x,y,k,w=1/s),x))/s)@((y-np.polyval(np.polyfit(x,y,k,w=1/s),x))/s) for _ in [0]) for k in(1,2)]])
print('with wobble: line needs %.2f min, curve needs %.2f min; 2 x log likelihood gain %.1f; curvature %.3f +- %.3f (%.1f errors)'%(a[1],b[1],2*(b[0]-a[0]),b[2][0],b[3],b[2][0]/b[3]))
rng=np.random.default_rng(1); g=[]
Y=y.copy(); 
for _ in range(4000):
    y=np.polyval(a[2],x)+rng.normal(0,np.hypot(s,a[1])); p,q=best_fast=None,None
    # fast: jitter grid of 25
    r=[]
    for k in(1,2):
        X=np.vander(x,k+1); m=-1e9
        for j in np.linspace(0,3,25):
            w=1/(s*s+j*j); c=np.linalg.solve((X*w[:,None]).T@X,(X*w[:,None]).T@y); d=y-X@c; m=max(m,-.5*(d*d*w).sum()+.5*np.log(w).sum())
        r.append(m)
    g.append(2*(r[1]-r[0]))
y=Y; print('chance that a steady but wobbling beat gives this gain or more: %.4f'%np.mean(np.array(g)>=2*(b[0]-a[0])))
