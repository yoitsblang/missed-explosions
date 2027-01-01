"""Is the galaxy fingerprint real? The control of entry 10 pushed the fakes into the gaps between real ratios.
Fair version: slide the whole real list in log ratio (same crowding, same coverage), and look for peaks against the local level."""
import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np,itertools,gal
p=np.load('gal_pairs.npy'); print(p.shape,p.dtype.names or p[:2])
a=[n for n in (p.dtype.names or [])]
import sys; k=p[2]==0 if 'clean' in sys.argv else p[2]>=0; zd,zs=p[0][k],p[1][k]; print('pairs',k.sum())
r=np.log((1+np.maximum(zd,zs))/(1+np.minimum(zd,zs))); r=r[r>np.log(1.01)]; print('disagree',len(r))
L=list(gal.GAL.values()); R=np.array(sorted(abs(np.log(x/y)) for x,y in itertools.combinations(L,2))); R=R[R>np.log(1.003)]; T=np.log(1.004)
g=np.linspace(np.log(1.003),np.log(1.802),200001); near=lambda x,t:np.abs(x[:,None]-R[None]).min(1)<t
far=~near(g,np.log(1.012)); print('room left for the fakes of entry 10: %.1f%% of the span'%(100*far.mean()),[round(float(np.exp(x)),4) for x in g[far][[0,-1]]] if far.any() else '')
inn=r[(r>g[0])&(r<g[-1])]; hit=lambda s:int(near(r+s,T).sum())
real=hit(0); S=np.r_[-np.arange(.004,.0401,.0005),np.arange(.004,.0401,.0005)]; H=np.array([hit(s) for s in S])
print('in the span',len(inn),'real',real,'slid lists median',np.median(H),'range',H.min(),H.max(),'at least as good',int((H>=real).sum()),'of',len(H))
# peaks: narrow window +-0.0015 against sidebands 0.004-0.02
c=np.arange(.012,.9,.0005); N=np.array([np.sum(np.abs(r-x)<.0015) for x in c]); B=np.array([np.sum((np.abs(r-x)>.004)&(np.abs(r-x)<.02))*.003/.032 for x in c]); s=(N-B)/np.sqrt(np.maximum(B,1)); o=np.argsort(-s); used=[]
NM=[(abs(np.log(gal.GAL[x]/gal.GAL[y])),x+'/'+y) for x,y in itertools.combinations(gal.GAL,2)]
for i in o:
    if s[i]<5 or len(used)>=24: break
    if any(abs(c[i]-u)<.004 for u in used): continue
    used.append(c[i]); m=[n for v,n in NM if abs(v-c[i])<.0025]; print('ratio %.4f  %4d found, %5.1f expected, %5.1f sigma  %s'%(np.exp(c[i]),N[i],B[i],s[i],', '.join(m[:5]) or 'no named pair'))
