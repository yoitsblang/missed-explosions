# picture tiles of the DR11 colour map at CDS, own small HEALPix (nested). cut(ra,dec,half) -> small picture, north up east left
import math,os,io,time,numpy as np,urllib.request,http.client,threading
from PIL import Image
BASE='/DESI-legacy-surveys/DR11/CDS_P_DESI-Legacy-Surveys_DR11_color'; HOST='alasky.cds.unistra.fr'
def spread(v):
    r=np.zeros_like(v); 
    for b in range(24): r|=((v>>b)&1)<<(2*b)
    return r
def compact(v):
    r=np.zeros_like(v)
    for b in range(24): r|=((v>>(2*b))&1)<<b
    return r
def face(ra,dec,o):
    """arrays -> face, x, y at order o (nested), as in Gorski 2005"""
    n=1<<o; z=np.sin(np.radians(dec)); tt=(np.mod(ra,360))/90.; za=abs(z); f=np.zeros(z.shape,np.int64); x=np.zeros(z.shape,np.int64); y=np.zeros(z.shape,np.int64)
    e=za<=2/3; t1=n*(.5+tt); t2=n*z*.75; jp=np.floor(t1-t2).astype(np.int64); jm=np.floor(t1+t2).astype(np.int64); ifp=jp//n; ifm=jm//n
    fe=np.where(ifp==ifm,(ifp%4)+4,np.where(ifp<ifm,ifp%4,(ifm%4)+8)); xe=jm%n; ye=n-jp%n-1
    nt=np.minimum(np.floor(tt),3).astype(np.int64); tp=tt-nt; tmp=n*np.sqrt(3*(1-za)); a=np.minimum(np.floor(tp*tmp).astype(np.int64),n-1); b=np.minimum(np.floor((1-tp)*tmp).astype(np.int64),n-1)
    fp=np.where(z>=0,nt,nt+8); xp=np.where(z>=0,n-b-1,a); yp=np.where(z>=0,n-a-1,b)
    return np.where(e,fe,fp),np.where(e,xe,xp),np.where(e,ye,yp)
_c=threading.local(); CA={}; stat=dict(n=0,t=0.,miss=0)
from concurrent.futures import ThreadPoolExecutor
FU={}; _P=ThreadPoolExecutor(3)
def pre(o,ps):
    for p in ps:
        k=(o,int(p))
        if k not in CA and k not in FU: FU[k]=_P.submit(_get,*k)
def tile(o,p):
    k=(o,p)
    if k in CA: return CA[k]
    a=FU.pop(k).result() if k in FU else _get(o,p)
    if len(CA)>90: CA.pop(next(iter(CA)))
    CA[k]=a; return a
def _get(o,p):
    f=f'{BASE}/Norder{o}/Dir{p//10000*10000}/Npix{p}.png'; t=time.time(); a=None
    for q in range(4):
        try:
            if getattr(_c,'c',None) is None: _c.c=http.client.HTTPSConnection(HOST,timeout=40)
            _c.c.request('GET',f,headers={'User-Agent':'research script'}); r=_c.c.getresponse(); b=r.read()
            if r.status==200: a=np.asarray(Image.open(io.BytesIO(b)).convert('RGBA')); break
            if r.status==404: break
            time.sleep(2*(q+1))
        except Exception: _c.c=None; time.sleep(1.5*(q+1))
    stat['n']+=1; stat['t']+=time.time()-t; stat['miss']+=a is None; return a
def cut(ra,dec,half=30,step=.8,o=9,flip=None):
    """half width and step in arcsec. returns (h,w,3) uint8 and mask"""
    m=int(half/step); g=np.arange(-m,m+1)*step/3600; dx,dy=np.meshgrid(-g,-g); d=dec+dy; r=ra-(-dx)/np.cos(np.radians(dec)) if False else ra+dx*1/np.cos(np.radians(d))
    F,X,Y=face(r.ravel(),d.ravel(),o+9); tx,ty,ix,iy=X>>9,Y>>9,X&511,Y&511; P=(F<<(2*o))+spread(tx)+(spread(ty)<<1); out=np.zeros((len(P),4),np.uint8)
    for p in np.unique(P):
        a=tile(o,int(p)); s=P==p
        if a is not None: out[s]=a[ix[s],iy[s]] if flip is None else flip(a,ix[s],iy[s])
    out=out.reshape(d.shape+(4,)); return out[...,:3],out[...,3]>0
