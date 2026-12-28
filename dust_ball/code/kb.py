# near infrared light between the stars: VHS J and K (stars cut out), inside .8R against 300 random places. kb.py n ra de R ...
import sys,io,urllib.request,urllib.parse,numpy as np; from astropy.io import fits
def one(n,ra,de,R):
    for nm,h in(('J','wfau.roe.ac.uk/P/VISTA/VHS/J'),('K','wfau.roe.ac.uk/P/VISTA/VHS/K')):
        N=800; f=.08; u='https://alasky.cds.unistra.fr/hips-image-services/hips2fits?'+urllib.parse.urlencode(dict(hips=h,width=N,height=N,fov=f,projection='TAN',coordsys='icrs',ra=ra,dec=de,format='fits'))
        try: d=fits.getdata(io.BytesIO(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research script'}),timeout=60).read())).astype(float)
        except Exception as e: print(n,nm,str(e)[:50]); continue
        if np.isfinite(d).mean()<.5: print(n,nm,'no picture'); continue
        ps=f*3600/N; m=np.nanmedian(d); s=1.48*np.nanmedian(abs(d-m)); k=np.nan_to_num(d,nan=9e9)>m+3.5*s
        for _ in range(4): k=k|np.roll(k,1,0)|np.roll(k,-1,0)|np.roll(k,1,1)|np.roll(k,-1,1)
        F=8; b=np.where(k,0,np.nan_to_num(d-m)); w=(~k).astype(float); B=b.reshape(N//F,F,N//F,F).sum((1,3)); W=w.reshape(N//F,F,N//F,F).sum((1,3)); y,x=np.mgrid[:N//F,:N//F]; a=(x-(N//F-1)/2)*ps*F; c=(y-(N//F-1)/2)*ps*F
        med=lambda q: B[q].sum()/max(W[q].sum(),1); v0=med(np.hypot(a,c)<.8*R); rng=np.random.default_rng(1); v=[]; lim=N/2*ps-R
        while len(v)<300:
            p,z=rng.uniform(-lim,lim,2)
            if np.hypot(p,z)>1.8*R: v.append(med(np.hypot(a-p,c-z)<.8*R))
        v=np.array(v); S=1.48*np.median(abs(v-np.median(v))); print('%s %s excess %.4f = %.1f scatters (pixel noise %.3f), scatter %.4f'%(n,nm,v0-np.median(v),(v0-np.median(v))/S,s,S),flush=True)
one(*[sys.argv[1]],*map(float,sys.argv[2:5]))
