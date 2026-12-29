# single exposures: does the hydrogen glow stand at the same place on different dates? two.py <id> <ra> <dec> [bands, default D3,D5]  -> ex/<id>.json
import sys,csv,io,os,re,time,json,math,urllib.request,urllib.parse,warnings,logging,numpy as np; warnings.simplefilter('ignore'); logging.disable(logging.CRITICAL); from concurrent.futures import ThreadPoolExecutor
from astropy.io import fits; from astropy.wcs import WCS
H={'User-Agent':'research script'}; BAD=sum(1<<b for b in (0,1,2,6,7,9,10,11,14,15,17,19,22,23,24,25,26,27))
def get(u,n=5):
    for k in range(n):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=90).read()
        except Exception as e: err=e; time.sleep(2+3*k)
    raise err
sys.path.insert(0,'TOOLS/glow'); from s3 import rng
from astropy.io.votable import parse as vparse
_cw={}
def cwave(d):
    if d not in _cw: _cw[d]=fits.open(f'TOOLS/neb/cal/swcs{d}.fits')['CWAVE'].data.astype('f4')
    return _cw[d]
def lst(ra,dec,bands):
    u='https://irsa.ipac.caltech.edu/SIA?'+urllib.parse.urlencode(dict(COLLECTION='spherex_dr1',POS=f'circle {ra} {dec} 0.002',RESPONSEFORMAT='VOTABLE')); t=vparse(io.BytesIO(get(u,9))).get_first_table(); n=[f.name for f in t.fields]; S={}
    for r in t.array:
        r=dict(zip(n,[str(x) for x in r])); bd=r['energy_bandpassname'][-2:]
        if bd in bands: m=re.search(r'"key"\s*:\s*"([^"]+)"',r.get('cloud_access','')); S[(r['obs_id'],bd)]=dict(t_min=float(r['t_min']),key=m.group(1) if m else None,acc=r['access_url'])
    return S
def stamp(k,ra,dec,hw=12):   # cut-out of one exposure straight from the public bucket: image, offsets in arcsec, wavelength
    b=rng(k,0,60000); h=fits.Header.fromstring(b[2880:25920]); w=WCS(h,naxis=2); px,py=[float(v) for v in w.all_world2pix([[ra,dec]],0,quiet=True)[0]]; x,y=int(round(px)),int(round(py))
    if not(hw<=x<2040-hw and hw<=y<2040-hw): return None
    o=25920+(y-hw)*2040*4; q=np.frombuffer(rng(k,o,o+(2*hw+1)*2040*4-1),'>f4').reshape(2*hw+1,2040)[:,x-hw:x+hw+1].astype(float); Y,X=np.mgrid[y-hw:y+hw+1,x-hw:x+hw+1]; a,d=w.all_pix2world(X,Y,0); return q,((a-ra+180)%360-180)*math.cos(math.radians(dec))*3600,(d-dec)*3600,float(cwave(int(re.search(r'D(\d)_spx',k).group(1)))[y,x])
def phot(st,rad=15.5):
    im,x,y,lam=st; r=np.hypot(x,y); ok=np.isfinite(im); i=r<rad; o=ok&(r>32)&(r<72)
    if o.sum()<40 or (i&ok).sum()<.7*max(i.sum(),10): return None
    sky=np.median(im[o]); sd=1.4826*np.median(abs(im[o]-sky)); return lam,float(im[i&ok].mean()-sky),float(sd/(i&ok).sum()**.5),float(sky)
def run(nm,ra,dec,bands=('D3','D5'),win=((1.70,2.06),(3.93,4.17)),keep=False):
    S=lst(ra,dec,bands); K=[]
    def one(k):
        try:
            st=stamp(S[k]['key'],ra,dec); 
            if st is None: return None
            if keep and any(a<st[3]<b for a,b in win): K.append((k[1],S[k]['t_min'],st[3],st[0].astype('f4'),st[1].astype('f4'),st[2].astype('f4')))
            p=phot(st); return None if p is None else (k[1],round(S[k]['t_min'],3),*p)
        except Exception as e: return ('ERR',repr(e)[:120])
    with ThreadPoolExecutor(8) as ex: L=list(ex.map(one,S))
    err=[l for l in L if l and l[0]=='ERR']; L=sorted([l for l in L if l and l[0]!='ERR'],key=lambda r:r[2]); json.dump(dict(id=nm,ra=ra,dec=dec,n=len(S),err=len(err),rows=L),open(f'ex/{nm}.json','w'))
    return (L,err,K) if keep else (L,err)
BW={'D1':39,'D2':41,'D3':41,'D4':35,'D5':112,'D6':128}
def line(L,band,l0,half=.09):   # strength of a line at l0 per half year pass: continuum (straight) + A*response
    R=np.array([r[1:5] for r in L if r[0]==band and abs(r[2]/l0-1)<half*(1 if band in('D1','D2','D3','D4') else .5)]); 
    if len(R)<6: return []
    s=l0/BW[band]/2.5066; g=np.exp(-.5*((R[:,1]-l0)/s)**2); off=g<.05
    if off.sum()<3: return []
    c=np.polyfit(R[off,1]-l0,R[off,2],1); y=R[:,2]-np.polyval(c,R[:,1]-l0); sc=1.4826*np.median(abs(y[off]-np.median(y[off]))); o=np.argsort(R[:,0]); P=[]; cur=[o[0]]
    for a,b in zip(o,o[1:]):
        if R[b,0]-R[a,0]>30: P.append(cur); cur=[]
        cur.append(b)
    P.append(cur); out=[]
    for p in P:
        p=np.array(p); m=g[p]>.3
        if m.sum()<1: continue
        q=p[m]; w=1/(R[q,3]**2+sc**2); A=(w*y[q]*g[q]).sum()/(w*g[q]**2).sum(); e=(w*g[q]**2).sum()**-.5; out.append((round(float(R[q,0].mean()),1),int(m.sum()),round(float(A),4),round(float(e),4)))
    return out
if __name__=='__main__':
    os.makedirs('ex',exist_ok=True); nm,ra,dec=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]); b=sys.argv[4].split(',') if len(sys.argv)>4 else ['D3','D5']; t=time.time(); L,e=run(nm,ra,dec,b); print(nm,len(L),'exposures',len(e),'errors',e[:2],round(time.time()-t),'s'); print('1.875 by date (MJD, shots, strength, error):',line(L,'D3',1.875)); print('4.052 by date:',line(L,'D5',4.052))
