# which calculated eclipse dates fall into observed TESS months, and the brightness there (TESScut, own aperture)
import sys,json,os,io,time,urllib.request,zipfile,csv,datetime,numpy as np
UA={'User-Agent':'research script'}
def orb():
    R=[]
    for r in csv.reader(open('orbits.csv')):
        if len(r)==4 and r[0].isdigit(): R.append((int(r[0]),*[(datetime.datetime.fromisoformat(x)-datetime.datetime(1858,11,17)).total_seconds()/86400 for x in r[2:]]))
    return R
ORB=orb()
def sectors(i,ra,dec):
    f=f'ts/{i}.json';os.makedirs('ts',exist_ok=True)
    if os.path.exists(f): return json.load(open(f))
    for k in range(3):
        try: d=json.load(urllib.request.urlopen(urllib.request.Request(f'https://mast.stsci.edu/tesscut/api/v0.1/sector?ra={ra:.5f}&dec={dec:.5f}',headers=UA),timeout=60));break
        except Exception as e: d=None;time.sleep(4)
    if d is None: return None
    s=[int(x['sector']) for x in d['results']];json.dump(s,open(f,'w'));return s
def hits(sec,tc,P,w0,wP):
    H=[]
    for s,a,b in ORB:
        if s not in sec: continue
        for n in range(int(np.ceil((a-tc)/P)),int(np.floor((b-tc)/P))+1): H.append((s,n,tc+n*P,np.hypot(w0,n*wP)))
    return H
def cut(i,ra,dec,s,sz=11):
    from astropy.io import fits
    f=f'tc/{i}_{s}.npz';os.makedirs('tc',exist_ok=True)
    if os.path.exists(f): z=np.load(f);return z['t'],z['F'],z['q']
    b=urllib.request.urlopen(urllib.request.Request(f'https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra={ra:.5f}&dec={dec:.5f}&y={sz}&x={sz}&units=px&sector={s}',headers=UA),timeout=110).read()
    z=zipfile.ZipFile(io.BytesIO(b));h=fits.open(io.BytesIO(z.read(z.namelist()[0])));d=h[1].data;t=d['TIME']+56999.5;F=d['FLUX'].astype('f4');q=d['QUALITY'];np.savez_compressed(f,t=t,F=F,q=q);return t,F,q
def lcurve(t,F,q,r=1.6):
    ok=(q==0)&np.isfinite(t);t=t[ok];F=F[ok];c=(F.shape[1]-1)/2;y,x=np.mgrid[:F.shape[1],:F.shape[2]];m=np.nanmedian(F,0);ap=np.hypot(x-c,y-c)<=r;bg=m<=np.nanpercentile(m,30)
    b=np.nanmedian(F[:,bg],1);f=np.nansum(F[:,ap],1)-ap.sum()*b;return t,f/np.nanmedian(f),b
