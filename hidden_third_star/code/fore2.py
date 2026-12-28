# forecast table: every eclipse 2027-2034, with and without the old plates
import numpy as np
from joint2 import *
rng=np.random.default_rng(2)
def tm(p,N,q): T0,P,ph,A,e,w,P3,tau,ci,Om,fl=split(p); t=T0+(N+q*ph)*P; n,r=anom(np.atleast_1d(t),e,P3,tau); return (t+(A*(r*np.sin(n+w)+e*np.sin(w)))[0]),ph
R={}
for a in ('111','101'):
    C=np.load(f'j2_{a}.npy'); I=rng.integers(len(C),size=800); ph=np.median([split(C[i,:11])[2] for i in I]); L=[]
    for N in range(130,400):
        for q in (0,1):
            v=np.array([tm(C[i,:11],N,q)[0] for i in I]); L.append((N,1-q,np.median(v),1440*np.percentile(abs(v-np.median(v)),68)))
    R[a]=np.array(L)
np.save('fore2.npy',np.stack([R['111'],R['101']])); 
A,B=R['111'],R['101']
S=np.array([59985.04294+10.935715*(r[0]) if r[1] else np.nan for r in A])
for k in range(0,len(A),34): print(int(A[k,0]),'%.4f'%A[k,2],'err %.1f'%A[k,3],'late %.1f'%(1440*(A[k,2]-S[k])),'without plates late %.1f +- %.1f'%(1440*(B[k,2]-S[k]),B[k,3]))
