# is the asymmetry in the sky or in my program? Same pairs, but old and new exchanged. swap.py <group files...>
from w4 import *
kS=NAM.index('SiIV')
def civ(q,e,u,i,C0):
    q,e,u,m,lam=prep(i,q,np.where(u,e,9e9),u,C0); X,G,T,SG=box(q,e,u,m,lam)
    for t in single(X,G,SG,m,mn=.08,sg=6.,ed=.05):
        if not 1262<t[6]<1531: continue
        R=comp((0,0,0,0,0,t[1])[:0]+t,X,SG,lam)
        if t[6]<1400 and np.isfinite(R[kS,0,1]) and R[kS,0,1]>3: continue
        return t
r=[0,0,0,0]
for f in sys.argv[1:]:
    z=np.load(f'sp/{int(f):06d}.npz'); a={k:z[k] for k in z.files}
    for k,i in enumerate(a['I']):
        for s in (0,1):
            A=(a['sf'][k],a['sv'][k],a['df'][k],a['dv'][k]); A=A if s==0 else (A[2],A[3],A[0],A[1]); g=flat(*ratio(*A)[:3],DD['Z'][i])
            if g is None: continue
            t=civ(g[0],g[1],g[2],i,np.zeros(M))
            if t is not None: r[2*s+(t[3]>0)]+=1
print(sys.argv[1:],'normal: deeper in newer',r[0],'shallower',r[1],'| exchanged: deeper in "newer" (=older)',r[2],'shallower',r[3])
