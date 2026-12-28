# stars or dust? every passed glow: unWISE W1 and WSSA 12um inside .8R against random places -> cls.jsonl
import json,math,io,os,time,urllib.request,urllib.parse,numpy as np; from astropy.io import fits
L=[json.loads(l) for l in open('lsb.jsonl')]; P=[r for r in L if isinstance(r.get('b'),float) and isinstance(r.get('r'),float) and r['b']>0 and r['r']>0 and math.hypot(r['b'],r['r'])>6 and r.get('frac',1)<=.01]
done={json.loads(l)['n'] for l in open('cls.jsonl')} if os.path.exists('cls.jsonl') else set()
def get(h,ra,de,f,N=300):
    u='https://alasky.cds.unistra.fr/hips-image-services/hips2fits?'+urllib.parse.urlencode(dict(hips=h,width=N,height=N,fov=f,projection='TAN',coordsys='icrs',ra=ra,dec=de,format='fits'))
    for t in range(3):
        try: return fits.getdata(io.BytesIO(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research script'}),timeout=90).read())).astype(float)
        except Exception as e: time.sleep(3)
for n,r in enumerate(P,1):
    if n in done: continue
    ra,de=map(float,r['k'].split(',')); R=max(r['R'],12); o=dict(n=n,k=r['k'],R=R)
    for nm,h,f in(('w1','CDS/P/unWISE/W1',.1),('w12','CDS/P/WISE/WSSA/12um',.15),('w4','CDS/P/allWISE/W4',.1)):
        d=get(h,ra,de,f)
        if d is None: continue
        N=300; ps=f*3600/N; y,x=np.mgrid[:N,:N]; a=(x-149.5)*ps; b=(y-149.5)*ps; rng=np.random.default_rng(1); lim=N/2*ps-R; c=np.nanmedian(d[np.hypot(a,b)<.8*R]); v=[]
        while len(v)<300:
            u,w=rng.uniform(-lim,lim,2)
            if np.hypot(u,w)>2*R: v.append(np.nanmedian(d[np.hypot(a-u,b-w)<.8*R]))
        v=np.array(v); m=np.median(v); s=1.48*np.median(abs(v-m)); o[nm]=[round(float(c-m),3),round(float((c-m)/max(s,1e-6)),1),round(float((v>=c).mean()),3)]
    open('cls.jsonl','a').write(json.dumps(o)+'\n')
