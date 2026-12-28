import sys,numpy as np
from joint2 import *
C=np.load(f'j2_{sys.argv[1]}.npy'); rng=np.random.default_rng(1); I=rng.integers(len(C),size=1500)
def tm(p,N,q=0.): T0,P,ph,A,e,w,P3,tau,ci,Om,fl=split(p); t=T0+(N+q*ph)*P; n,r=anom(np.atleast_1d(t),e,P3,tau); return t+(A*(r*np.sin(n+w)+e*np.sin(w)))[0]
print('old epochs, shift in hours against the satellite clock: predicted by this fit, measured')
for (y,h,s),N in zip(old,oN):
    v=np.array([24*(tm(C[i,:11],N)-T00-N*P00) for i in I]); print('  %.0f  %.2f +- %.2f   measured %.1f +- %.1f'%(y,np.median(v),np.std(v),h,s))
from datetime import datetime,timedelta
d=lambda m:(datetime(1858,11,17)+timedelta(days=float(m))).strftime('%d %b %Y')
# conjunctions of the third star: z largest = pair far away = third star in front
for nm,th in(('third star in front of the pair',np.pi/2),('third star behind the pair',-np.pi/2)):
    V=[]
    for i in I:
        T0,P,ph,A,e,w,P3,tau,ci,Om,fl=split(C[i,:11]); n=th-w; u=2*np.arctan2(np.sqrt(1-e)*np.sin(n/2),np.sqrt(1+e)*np.cos(n/2)); V.append(tau+P3*(u-e*np.sin(u))/2/np.pi+P3*np.arange(-12,12))
    V=np.array(V); 
    for lo,hi in((57000,59500),(59500,63000),(63000,67500)):
        o=[]
        for r in V:
            k=r[(r>=lo-400)&(r<hi+400)]; o+=list(k)
        o=np.array(sorted(o)); 
        if len(o)<700: continue
        # cluster
        br=np.where(np.diff(o)>500)[0]; 
        for g in np.split(o,br+1):
            if len(g)>700: print('  %s: %s  (68%%: %s to %s)'%(nm,d(np.median(g)),d(np.percentile(g,16)),d(np.percentile(g,84))))
