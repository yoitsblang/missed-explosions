# one thrown-away sky per night of Sloan-V (both telescopes), random order, one connection -> new/<obs>_<mjd>_<field>.npz ; sky5.py [json list of rows]
import sys,json,time,os,io,urllib.request,numpy as np; from astropy.io import fits
sys.path.insert(0,'DATA/fastwind'); from fv import urlv
D=1e-4*np.log(10); L0=np.log(3650.); N=int((np.log(10350)-L0)/D)+1; G=L0+np.arange(N)*D; os.makedirs('new',exist_ok=True)
import http.client
C=[None]
def get(u):   # one connection that stays open
    if C[0] is None: C[0]=http.client.HTTPSConnection('data.sdss.org',timeout=90)
    try:
        C[0].request('GET',u,headers={'User-Agent':'research script'}); r=C[0].getresponse(); b=r.read()
    except Exception: C[0].close(); C[0]=None; raise
    if r.status!=200: raise Exception('status %d'%r.status)
    if (r.getheader('Connection') or '').lower()=='close': C[0].close(); C[0]=None
    return b
def one(o,f,m,c):
    b=get(urlv(f,m,c)[len('https://data.sdss.org'):]); h=fits.open(io.BytesIO(b)); t=h[1].data; s=np.interp(G,t['LOGLAM']*np.log(10),t['SKY'],left=np.nan,right=np.nan).astype('f4'); H=h[0].header
    np.savez(f'new/{o}_{m}_{f}.npz',s=s,k=np.array([float(H.get(k) or np.nan) for k in ('TAI-BEG','TAI-END','EXPTIME','NEXP','ALT','AZ','AIRMASS')]))
if __name__=='__main__':
    O=json.load(open('v5.json')); rng=np.random.default_rng(1)
    if len(sys.argv)>1: L=json.load(open(sys.argv[1]))
    else:
        by={}
        for o in O: by.setdefault((o[0],o[2]),[]).append(o)
        L=[v[rng.integers(len(v))] for v in by.values()]; rng.shuffle(L)
    t0=time.time(); bad=0; fail=0
    for n,(o,f,m,c,k) in enumerate(L):
        if os.path.exists('STOP5'): break
        if os.path.exists(f'new/{o}_{m}_{f}.npz'): continue
        for tr in range(2):
            try: one(o,f,m,c); time.sleep(.7); fail=0; break
            except Exception as e: err=repr(e)[:70]; fail+=1; time.sleep(min(120,8*fail))
        else: bad+=1; print('bad',o,f,m,err,flush=True)
        if n%50==0: print(n,len(L),round(time.time()-t0),'s',flush=True)
    print('done bad',bad)
