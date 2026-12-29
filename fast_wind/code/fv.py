# fv.py out.npz url  (edge venv): Sloan-V or BOSS spectrum onto the common grid; also fetches with one connection
import sys,urllib.request,io,numpy as np; from astropy.io import fits
D=2.3e-4; L0=np.log(3600.); N=4380
def grid(w,f,v):
    f,v,w=np.array(f,float),np.array(v,float),np.array(w,float); v[~np.isfinite(v)|~np.isfinite(f)|(v<0)]=0; f[v<=0]=0; K=np.floor((np.log(w)-L0)/D+.5).astype(int); k=(K>=0)&(K<N); a=np.bincount(K[k],v[k],N); b=np.bincount(K[k],(v*f)[k],N); return (b/np.maximum(a,1e-30)*(a>0)).astype('f4'),a.astype('f4')
def get(u):
    b=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research script'}),timeout=90).read(); h=fits.open(io.BytesIO(b)); t=h[1].data; n=[c.lower() for c in t.names]; g=lambda x:t[t.names[n.index(x)]]; return grid(10**g('loglam'),g('flux'),g('ivar'))
def urlv(field,mjd,cat,run='v6_2_1'): return f"https://data.sdss.org/sas/dr20/spectro/boss/redux/{run}/spectra/epoch/lite/{int(field)//1000:03d}XXX/{int(field):06d}/{mjd}/spec-{int(field):06d}-{mjd}-{cat}.fits"
if __name__=='__main__':
    f,v=get(sys.argv[2]); np.savez(sys.argv[1],f=f,v=v); print(sys.argv[1],(v>0).sum(),np.median(f[v>0]))
