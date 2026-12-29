import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import sys,time,numpy as np
from concurrent.futures import ThreadPoolExecutor
from hdr import header,rng
f=sys.argv[1]; s,n,dt=header(f); B=int(48e6)//dt.itemsize
C=['TARGETID','HEALPIX','Z','ZWARN','CHI2','NPIXELS','SPECTYPE','SUBTYPE','DELTACHI2','TARGET_RA','TARGET_DEC','PMRA','PMDEC','EBV','FLUX_G','FLUX_R','FLUX_Z','FLUX_W1','FLUX_W2','FLUX_IVAR_W2','REF_ID','REF_CAT','GAIA_PHOT_G_MEAN_MAG','GAIA_PHOT_BP_MEAN_MAG','GAIA_PHOT_RP_MEAN_MAG','PARALLAX','DESI_TARGET','SCND_TARGET','MWS_TARGET','COADD_EXPTIME','MEAN_FIBER_RA','MEAN_FIBER_DEC','TSNR2_LRG','ZCAT_PRIMARY']
C=[c for c in C if c in dt.names]
def one(i):
    a=i*B; b=min(n,a+B); W=(b-a)*dt.itemsize
    for k in range(8):
        try:
            d=rng(f,s+a*dt.itemsize,s+b*dt.itemsize,180)
            if len(d)==W: break
        except Exception as e: time.sleep(3+4*k)
    else: return i,None,None,0
    r=np.frombuffer(d,dt); m=(r['COADD_FIBERSTATUS']==0)&(np.char.strip(r['MORPHTYPE'])==b'PSF')
    g=r['GAIA_PHOT_G_MEAN_MAG']; w1,w2,iv=r['FLUX_W1'],r['FLUX_W2'],r['FLUX_IVAR_W2']
    m&=(g>0)&(g<20)&(w2>0)&(w1<1.04*w2)&(w2*w2*iv>100)
    z=r['ZCAT_PRIMARY']; m&=(z==b'T')|(z==1) if z.dtype.kind!='S' else (z==b'T')
    q=np.char.strip(r['SPECTYPE'])==b'QSO'; ctl=m&q&(r['TARGETID']%211==0)
    return i,r[C][m&~q].copy(),r[C][ctl].copy(),int((m&q).sum())
N=-(-n//B); t=time.time(); A=[];K=[];nq=0;bad=[]
with ThreadPoolExecutor(3) as ex:
    for i,x,y,c in ex.map(one,range(N)):
        if x is None: bad.append(i); continue
        A.append(x);K.append(y);nq+=c
        if i%20==0: print(i,N,sum(map(len,A)),nq,round(time.time()-t),'s',flush=True)
A=np.concatenate(A);K=np.concatenate(K); np.savez_compressed('z_'+f.replace('.fits','.npz'),A=A,K=K,nq=nq,bad=bad)
print(f,'rows',n,'not QSO',len(A),'QSO same cuts',nq,'control',len(K),'bad blocks',bad,round(time.time()-t),'s')
