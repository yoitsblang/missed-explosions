# how often does pure chance reach 6.24 with the same rules? same clean slices, 60 wrong drifts each, star and sky scans
import numpy as np,sys,json
import s1a; from s1a import *
from s1b import pers
P0=s1a.path; mx=[]; 
for ch in map(int,sys.argv[1:]):
    X=[norm(np.load(f'npy/gj{i}_{ch}.npy'),ch*N) for i in range(6)];f0=M[0]['fch1']+M[0]['foff']*(ch+.5)*N
    for on,off in(((0,2,4),(1,3,5)),((1,3,5),(0,2,4))):
        for sg in list(np.arange(.55,.95,.05))+list(np.arange(1.05,1.5,.05))+list(-np.arange(.55,1.5,.1)):
            b=0
            for half in(0.,.5):
                z=stack(X,on,f0,sg,half);k=np.where(z>5.3)[0]
                if len(k):
                    v=pers(X,k,half,f0,sg,on);w=pers(X,k,half,f0,sg,off);ok=(v>=2).all(0)&(w<3).all(0)
                    if ok.any(): b=max(b,float(z[k[ok]].max()))
            mx.append((ch,float(sg),on[0],b))
    a=np.array([m[3] for m in mx if m[0]==ch]);print(ch,len(a),'trials; >5.5',(a>5.5).sum(),'>5.8',(a>5.8).sum(),'>6.0',(a>6.0).sum(),'>6.24',(a>=6.24).sum(),'highest',np.sort(a)[-4:].round(2),flush=True)
json.dump(mx,open('emp.json','w'))
