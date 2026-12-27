# python plate.py ra dec r": is the disc also in other surveys? disc minus surrounding ring, against 300 empty control places in the same field
import sys,io,urllib.request,urllib.parse,numpy as np,time; from astropy.io import fits
a,d,r=map(float,sys.argv[1:4]); st=1.; n=600; rng=np.random.default_rng(7)
def get(id):
    u='https://alasky.cds.unistra.fr/hips-image-services/hips2fits?'+urllib.parse.urlencode(dict(hips=id,width=n,height=n,fov=n*st/3600,projection='TAN',ra=a,dec=d,format='fits'))
    for k in range(3):
        try: x=fits.open(io.BytesIO(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research script'}),timeout=120).read()))[0].data.astype(float); return x if x.ndim==2 else None
        except Exception as e: er=str(e)[:70]; time.sleep(3)
    print(id,er); return None
yy,xx=np.mgrid[:n,:n]; g0=None
def val(x,m,cx,cy):
    q=np.hypot(xx-cx,yy-cy); i=(q<r)&(q>1.8)&m; o=(q>r*1.6)&(q<r*3.2)&m
    return np.nan if i.sum()<.45*np.pi*r*r or o.sum()<60 else np.median(x[i])-np.median(x[o])
ref=get('CDS/P/DECaPS/DR2/i'); s=ref-np.nanmedian(ref); sd=1.48*np.nanmedian(abs(s)); m0=s>8*sd
def grow(m,k):
    for _ in range(k): m=m|np.roll(m,1,0)|np.roll(m,-1,0)|np.roll(m,1,1)|np.roll(m,-1,1)
    return m
for id,k in (('CDS/P/DECaPS/DR2/g',1),('CDS/P/DECaPS/DR2/r',1),('CDS/P/DECaPS/DR2/i',1),('CDS/P/DECaPS/DR2/z',1),('CDS/P/DSS2/blue',2),('CDS/P/DSS2/red',2),('CDS/P/DSS2/NIR',2),('CDS/P/SkyMapper/DR4/g',2),('CDS/P/SkyMapper/DR4/r',2),('CDS/P/PanSTARRS/DR1/g',1),('CDS/P/PanSTARRS/DR1/r',1),('CDS/P/PanSTARRS/DR1/i',1),('ov-gso/P/GALEX/NUV',2),('CDS/P/GALEXGR6_7/NUV',2)):
    x=get(id)
    if x is None or not np.isfinite(x).mean()>.9 or np.nanstd(x)==0: print(id,'no picture'); continue
    m=~grow(m0,k)&np.isfinite(x); v=val(x,m,n/2-.5,n/2-.5); C=[]
    while len(C)<300:
        cx,cy=rng.uniform(40,n-40,2)
        if np.hypot(cx-n/2,cy-n/2)<40: continue
        w=val(x,m,cx,cy); C.append(w)
    C=np.array(C); C=C[np.isfinite(C)]; s=1.48*np.median(abs(C-np.median(C))); print(f'{id:28s} disc {v:10.4g}  controls {np.median(C):9.3g} +- {s:8.3g}  = {(v-np.median(C))/s:6.1f} sigma, {int((C>=v).sum())} of {len(C)} as high')
