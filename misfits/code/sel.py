import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np,csv,collections
FF=['main-dark','sv3-dark','sv1-dark','sv2-dark']; D=[np.load(f'z_zpix-{f}.npz')['A'] for f in FF]; C=[c for c in D[0].dtype.names if all(c in d.dtype.names for d in D)]
dt=[(c,D[0].dtype[c]) for c in C]+[('SP','U10')]; A=np.concatenate([np.array([tuple(r)+(f,) for r in d[C].tolist()],dt) for d,f in zip(D,FF)]); _,i=np.unique(A['TARGETID'],return_index=True); A=A[i]
G={}
for r in csv.DictReader(open('gaia.csv')):
    k=int(r['qid']); 
    if k not in G or float(r['s'])<float(G[k]['s']): G[k]=r
F=lambda v:float(v) if v else np.nan
sig=np.full(len(A),np.nan); sep=sig.copy(); gm=sig.copy(); gra=sig.copy()
for j,t in enumerate(A['TARGETID'].tolist()):
    r=G.get(t)
    if not r: continue
    sep[j]=F(r['s']); gm[j]=F(r['m']); v=[abs(F(r[a])/F(r[b])) for a,b in(('parallax','parallax_error'),('pmra','pmra_error'),('pmdec','pmdec_error'))]; sig[j]=max(v)
Q=np.load('qcat.npy'); qi={t:k for k,t in enumerate(Q['TARGETID'].tolist())}
inq=np.array([t in qi for t in A['TARGETID'].tolist()]); sp=np.char.strip(A['SPECTYPE']).astype(str); g=lambda c:np.array([Q[c][qi[t]] if t in qi else np.nan for t in A['TARGETID'].tolist()])
still=sig<4; z,zq,zr=g('Z'),g('Z_QN'),g('Z_RR')
print('all',len(A),'no Gaia match',np.isnan(sep).sum(),'no motion values',(np.isnan(sig)&~np.isnan(sep)).sum(),'still',still.sum())
for s in('GALAXY','STAR'):
    m=sp==s; print(s,m.sum(),'still',(m&still).sum(),'in QSO cat',(m&inq).sum(),'still & not in cat',(m&still&~inq).sum(), 'still & in cat',(m&still&inq).sum())
m=still&inq; d=abs(z-A['Z'])/(1+z); print('in cat: cat z = zcat z',(d[m]<.01).sum(),'differs',(d[m]>=.01).sum()); d2=abs(z-zq)/(1+z); print('cat z vs QuasarNet z agree',(d2[m]<.05).sum(),'disagree',(d2[m]>=.05).sum())
r=A['CHI2']/A['NPIXELS']; m=still&~inq
for s in('GALAXY','STAR'):
    k=m&(sp==s); print(s,'z<0.5',(k&(A['Z']<.5)).sum(),'0.5-1',(k&(A['Z']>=.5)&(A['Z']<1)).sum(),'>1',(k&(A['Z']>=1)).sum(),'chi2 med',np.median(r[k]),collections.Counter(np.char.strip(A['SUBTYPE'][k]).tolist()).most_common(8))
np.savez_compressed('sel.npz',A=A,sig=sig,sep=sep,gm=gm,inq=inq,z=z,zq=zq,zr=zr)
