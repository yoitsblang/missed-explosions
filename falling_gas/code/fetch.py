# spectra of the bright quasars, rebinned to 69 km/s steps; one connection, stops when the file STOP exists. fetch.py rmin rmax
import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import sys,time,numpy as np; from spg import post
R=np.load('bright.npy'); _,i=np.unique(R['TARGETID'],return_index=True); R=R[i]; r=22.5-2.5*np.log10(R['FLUX_R']); lo,hi=float(sys.argv[1]),float(sys.argv[2]); R=R[(r>=lo)&(r<hi)]; R=R[np.argsort(-R['FLUX_R'])]
W=3600+.8*np.arange(7781); D=2.3e-4; L0=np.log(3600.); N=4380; K=np.floor((np.log(W)-L0)/D+.5).astype(int); B=600; t0=time.time(); got=0
for a in range(0,len(R),B):
    f=f'sp/{sys.argv[2]}_{a:06d}.npz'
    if os.path.exists(f): continue
    if os.path.exists('STOP'): break
    q=R[a:a+B]; ids=[]
    for j in range(0,len(q),200): ids+=[(x['sparcl_id'],int(x['specid']),x['redshift']) for x in post('find',dict(limit=500),dict(outfields=['sparcl_id','specid','redshift'],search=[['data_release','DESI-DR1'],['specprimary',True],['specid']+[int(t) for t in q['TARGETID'][j:j+200]]]))[1:]]
    T=[];F=[];V=[]
    for j in range(0,len(ids),50):
        for s in post('spectras',dict(include='specid,flux,ivar',format='json'),[x[0] for x in ids[j:j+50]])[1:]:
            fl,iv=np.array(s['flux'],float),np.array(s['ivar'],float)
            if len(fl)!=len(W): continue
            iv[~np.isfinite(iv)|~np.isfinite(fl)]=0; fl[iv<=0]=0; w=np.bincount(K,iv,N); v=np.bincount(K,iv*fl,N); T.append(int(s['specid'])); F.append((v/np.maximum(w,1e-30)*(w>0)).astype('f4')); V.append(w.astype('f4'))
        time.sleep(1.)
    np.savez(f,T=np.array(T),F=np.array(F),V=np.array(V)); got+=len(T); print(a,len(q),len(ids),len(T),got,round(time.time()-t0),'s',flush=True)
print('done',got,round(time.time()-t0),'s')
