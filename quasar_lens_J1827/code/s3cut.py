# small cutouts from the big public Euclid mosaics by byte ranges (no login, no full download). from s3cut import cut -> (array, WCS header)
import http.client,threading,re,numpy as np,urllib.request
from concurrent.futures import ThreadPoolExecutor as T
from astropy.io import fits; from astropy.wcs import WCS
H='nasa-irsa-euclid-dr1.s3.us-east-1.amazonaws.com'; loc=threading.local()
def rng(key,a,b):
    for k in range(5):
        try:
            c=getattr(loc,'c',None)
            if c is None: c=loc.c=http.client.HTTPSConnection(H,timeout=40)
            c.request('GET','/'+key,headers={'Range':f'bytes={a}-{b}','User-Agent':'research script'}); r=c.getresponse(); d=r.read()
            if r.status in(200,206) and len(d)==b-a+1: return d
            if r.status in(403,404): raise RuntimeError(r.status)
            loc.c=None
        except RuntimeError: raise
        except Exception: loc.c=None
    raise IOError(key)
def cut(key,ra,dec,arcsec,ex=None):
    h=b''; hd=None; off=0
    for ext in range(3):
        h=b''; p=off
        while True:
            q=rng(key,p,p+28799); i=None
            for j in range(0,len(q),2880):
                h+=q[j:j+2880]
                if any(h[-2880:][m:m+8]==b'END     ' for m in range(0,2880,80)): i=j+2880; break
            if i is not None: p+=i; break
            p+=28800
        hd=fits.Header.fromstring(h.decode('latin1')); 
        if hd.get('NAXIS',0)>=2: break
        off=p
    w=WCS(hd); nx,ny,bp=hd['NAXIS1'],hd['NAXIS2'],hd['BITPIX']; B=abs(bp)//8; s=abs(w.wcs.cd[1,1])*3600 if w.wcs.has_cd() else abs(w.wcs.cdelt[1]*w.wcs.get_pc()[1,1])*3600
    x,y=w.all_world2pix([[ra,dec]],0)[0]; n=int(arcsec/2/s); x0,x1,y0,y1=max(0,int(x)-n),min(nx-1,int(x)+n),max(0,int(y)-n),min(ny-1,int(y)+n)
    f=lambda r: np.frombuffer(rng(key,p+(r*nx+x0)*B,p+(r*nx+x1+1)*B-1),{-32:'>f4',-64:'>f8',16:'>i2',32:'>i4',8:'u1'}[bp])
    o=np.array(list((ex or T(40)).map(f,range(y0,y1+1)))); hh=w.to_header(); hh['CRPIX1']-=x0; hh['CRPIX2']-=y0; return o.astype('f4' if bp<0 else 'i4'),hh,s
