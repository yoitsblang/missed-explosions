# BRIGHT point source spectrum (tolerant of the imperfect light model); faint one is spx.py; faint point source spectrum from SPHEREx single exposures (range reads, nothing big is stored). spx.py <name> <ra> <dec> [part parts]
import sys,json,time,numpy as np; sys.path.insert(0,'TOOLS/neb'); sys.path.insert(0,'TOOLS/edge'); import two; from two import lst; from viz import viz; from concurrent.futures import ThreadPoolExecutor
import re,math; from two import rng,cwave; from astropy.io import fits; from astropy.wcs import WCS
def stamp(k,ra,dec,hw=12):      # like two.stamp, but the header of D1/D2 is longer: the start of the picture is read from the END card
    b=rng(k,0,70000); e=next(i for i in range(2880,len(b),80) if b[i:i+80].rstrip()==b'END'); o0=(e//2880+1)*2880; w=WCS(fits.Header.fromstring(b[2880:o0]),naxis=2); px,py=[float(v) for v in w.all_world2pix([[ra,dec]],0,quiet=True)[0]]; x,y=int(round(px)),int(round(py))
    if not(hw<=x<2040-hw and hw<=y<2040-hw): return None
    o=o0+(y-hw)*2040*4; q=np.frombuffer(rng(k,o,o+(2*hw+1)*2040*4-1),'>f4').reshape(2*hw+1,2040)[:,x-hw:x+hw+1].astype(float); Y,X=np.mgrid[y-hw:y+hw+1,x-hw:x+hw+1]; a,d=w.all_pix2world(X,Y,0); return q,((a-ra+180)%360-180)*math.cos(math.radians(dec))*3600,(d-dec)*3600,float(cwave(int(re.search(r'D(\d)_spx',k).group(1)))[y,x])
nm,ra,dec=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]); t0=time.time(); cd=np.cos(np.radians(dec))
S=lst(ra,dec,('D1','D2','D3','D4','D5','D6')); print(nm,len(S),'exposures',round(time.time()-t0),flush=True)
for k in range(4):
    try: G=viz('I/355/gaiadr3',ra,dec,75,'RA_ICRS,DE_ICRS,Gmag'); break
    except Exception: time.sleep(5)
N=[((float(r[0])-ra)*cd*3600,(float(r[1])-dec)*3600,float(r[2])) for r in G if r[2]]; N=[n for n in N if np.hypot(n[0],n[1])>3 and n[2]<20.5]; print('neighbours',[(round(a),round(b),round(m,1)) for a,b,m in N],flush=True)
def one(k):
    try:
        st=stamp(S[k]['key'],ra,dec,12)
        if st is None: return None
        q,x,y,l=st; r=np.hypot(x,y); u=(r<45)&np.isfinite(q); fw=6.0+0.45*l; s=np.hypot(fw,6.15*.8)/2.355
        T=[np.exp(-.5*((x-a)**2+(y-b)**2)/s**2) for a,b in [(0,0)]+[(n[0],n[1]) for n in N if np.hypot(n[0],n[1])<50]]; A=np.stack([t[u] for t in T]+[np.ones(u.sum()),x[u]/40,y[u]/40],1); v=q[u]; w=np.ones(len(v))
        for _ in range(4): c,*_=np.linalg.lstsq(A*w[:,None],v*w,rcond=None); R=v-A@c; sd=1.4826*np.median(abs(R-np.median(R))); tol=np.maximum(4*sd,.15*abs(c[0])*(r[u]<14)); w=(abs(R)<tol).astype(float)
        if (w[(r[u]<7)]==0).any(): return None
        C=np.linalg.pinv((A*w[:,None]).T@(A*w[:,None])); om=2*np.pi*s*s/206264.8**2*1e12  # MJy/sr -> uJy
        return (l,float(c[0]*om),float(np.hypot(sd*C[0,0]**.5,.02*c[0])*om),k[1],S[k]['t_min'],float(np.median(q)))
    except Exception as e: return ('ERR',repr(e)[:80])
with ThreadPoolExecutor(12) as ex: L=list(ex.map(one,S))
err=[l for l in L if l and l[0]=='ERR']; L=sorted(l for l in L if l and l[0]!='ERR'); json.dump(L,open(f'spx/{nm}.json','w')); a=np.array([l[:3] for l in L]); print('good',len(L),'errors',len(err),err[:2],round(time.time()-t0),'s')
E_=np.exp(np.arange(np.log(.75),np.log(5.0),.06))
for lo,hi in zip(E_,E_[1:]):
    i=(a[:,0]>=lo)&(a[:,0]<hi)
    if i.sum()>2: w=1/a[i,2]**2; m=(a[i,1]*w).sum()/w.sum(); print('%.3f um  %7.1f +- %.1f uJy  n %d  median %.1f'%((lo*hi)**.5,m,w.sum()**-.5,i.sum(),np.median(a[i,1])))
