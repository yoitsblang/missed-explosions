# both spectra of every pair on one grid (69 km/s steps), one connection; stops when the file STOP exists
import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import sys,time,numpy as np; sys.path.insert(0,'TOOLS'); from spg import post
Z=np.load('list.npz'); S,DD,MM=Z['S'],Z['D'],Z['main']; IX=np.load('idx.npy'); D=2.3e-4; L0=np.log(3600.); N=4380; B=500 if len(sys.argv)<2 else int(sys.argv[1]); t0=time.time(); got=0
def sid(p,m,f,run): return (int(p)<<50)|(int(f)<<38)|((int(m)-50000)<<24)|(run<<10)
def grid(w,f,v):
    f,v,w=np.array(f,float),np.array(v,float),np.array(w,float); v[~np.isfinite(v)|~np.isfinite(f)|(v<0)]=0; f[v<=0]=0; K=np.floor((np.log(w)-L0)/D+.5).astype(int); k=(K>=0)&(K<N); a=np.bincount(K[k],v[k],N); b=np.bincount(K[k],(v*f)[k],N); return (b/np.maximum(a,1e-30)*(a>0)).astype('f4'),a.astype('f4')
def spec(X):
    O={}
    for j in range(0,len(X),50):
        for s in post('spectras',dict(include='sparcl_id,specid,flux,ivar,wavelength',format='json'),X[j:j+50])[1:]: O[s['sparcl_id']]=grid(s['wavelength'],s['flux'],s['ivar'])
        time.sleep(.6)
    return O
def desi(ids):
    X={}
    for j in range(0,len(ids),200): X.update({x['sparcl_id']:int(x['specid']) for x in post('find',dict(limit=500),dict(outfields=['sparcl_id','specid'],search=[['data_release','DESI-DR1'],['specprimary',True],['specid']+[int(t) for t in ids[j:j+200]]]))[1:]})
    return {X[k]:v for k,v in spec(list(X)).items()}
for a in range(0,len(S),B):
    f=f'sp/{a:06d}.npz'
    if os.path.exists(f): continue
    if os.path.exists('STOP'): break
    d=DD[a:a+B]; ids=[str(IX['id'][m]) for m in MM[a:a+B]]; A=spec(ids); E=desi(d['TARGETID'].tolist()); I=[];R=[[],[],[],[]]
    for i in range(len(ids)):
        s=A.get(ids[i]); e=E.get(int(d['TARGETID'][i]))
        if s is None or e is None: continue
        I.append(a+i); [R[k].append(x) for k,x in enumerate((*s,*e))]
    np.savez(f,I=np.array(I),**{n:np.array(x) for n,x in zip(('sf','sv','df','dv'),R)}); got+=len(I); print(a,len(ids),len(A),len(E),len(I),got,round(time.time()-t0),'s',flush=True)
print('done',got,round(time.time()-t0),'s')
