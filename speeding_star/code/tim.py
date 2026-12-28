# joint clock: Gaia points + every TESS sector (own barycentric time, TCB->TDB for Gaia). steady beat against a beat that speeds up or slows down
import sys,types; s=open('g2t.py').read().split("def cut(")[0]; exec(s)
from astropy.time import Time; from astropy.coordinates import SkyCoord,EarthLocation; import astropy.units as u
m=types.ModuleType('numba'); m.njit=lambda *a,**k:(a[0] if a and callable(a[0]) else (lambda f:f)); m.prange=range; sys.modules['numba']=m; import hl
Gc=EarthLocation.from_geocentric(0,0,0,unit=u.m); os.makedirs('t5',exist_ok=True)
def cutt(r,sc):
    f=f"t5/{r['wd'][:9]}_{sc}.npz"
    if os.path.exists(f): z=np.load(f); return z['t'],z['y'],float(z['m']),float(z['sh'])
    for k in range(3):
        try: b=urllib.request.urlopen(urllib.request.Request(f"https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra={r['ra']:.5f}&dec={r['dec']:.5f}&y=11&x=11&units=px&sector={sc}",headers=UA),timeout=60).read(); break
        except Exception as e: er=e; time.sleep(3)
    else: raise er
    z=zipfile.ZipFile(io.BytesIO(b)); d=fits.open(io.BytesIO(z.read(z.namelist()[0])))[1].data; F=d['FLUX'].astype(float); t=d['TIME'].astype(float); tc=d['TIMECORR'].astype(float); ok=np.isfinite(t)&np.isfinite(tc)&(d['QUALITY']==0)&np.isfinite(F).all((1,2)); F,t,tc=F[ok],t[ok],tc[ok]; raw=t-tc
    n=np.linspace(raw[0],raw[-1],40); c=Time(n+2457000,format='jd',scale='tdb',location=Gc).light_travel_time(SkyCoord(r['ra']*u.deg,r['dec']*u.deg)).to_value('day'); own=raw+np.interp(raw,n,c); sh=np.median(own-t)*86400
    md=np.median(F,0); low=md<np.percentile(md,30); bg=np.median(F[:,low],1); y=F[:,4:7,4:7].sum((1,2))-9*bg; me=np.median(y); dt=np.median(np.diff(t)); k=int(round(.12/dt)); o=np.ones(k)
    y=y-np.convolve(y,o,'same')/np.convolve(np.ones(len(y)),o,'same'); sd=1.48*np.median(abs(y)); g=abs(y)<4*sd; y=y[g]; own=own[g]; y=y-np.convolve(y,o,'same')/np.convolve(np.ones(len(y)),o,'same')
    np.savez_compressed(f,t=own+56999.5,y=y.astype('f4'),m=me,sh=sh); return own+56999.5,y,me,sh
def run(n):
    r=[x for x in L if x['wd'].startswith(n)][0]; S=[s if isinstance(s,int) else s[0] for s in SE(r)]; S=[s for s in S if s>=27]
    a=hl.bands(r['id'])['g']; t,y,e=a.T; t=t-1.550519768e-8*(t+2400000.5-2443144.5); T0=t.mean(); t=t-T0
    D=[]
    def g(sc):
        try: return sc,cutt(r,sc)
        except Exception as ex: return sc,None
    with T(3) as p: D=[(sc,q) for sc,q in p.map(g,S) if q and len(q[0])>500]
    nh=2; f0=r['f']
    def gres(f,fd):
        ph=2*np.pi*(f*t+.5*fd*t*t); X=np.stack([np.ones(len(t))]+[w(h*ph) for h in range(1,nh+1) for w in(np.cos,np.sin)],1)/e[:,None]; c,*_=np.linalg.lstsq(X,y/e,rcond=None); return c,((y/e-X@c)**2).sum()
    for _ in range(3): 
        F=np.linspace(f0-3e-4,f0+3e-4,601); q=[gres(f,0)[1] for f in F]; f0=F[int(np.argmin(q))]
    j2=min(q)/(len(t)-2*nh-2); 
    P=[]  # TESS phase of the first wave at a reference time in each sector, with f0
    for sc,(tt,yy,me,sh) in D:
        x=tt-T0; tm=x.mean(); 
        c=(yy*np.exp(-2j*np.pi*f0*(x-tm))).sum()*2/len(x); q=np.arange(f0-4,f0+4,.05); q=q[abs(q-f0)>.1]; nz=np.sqrt(np.mean([abs((yy*np.exp(-2j*np.pi*v*(x-tm))).sum()*2/len(x))**2 for v in q])/2)
        P.append((sc,tm,np.angle(c)/2/np.pi,nz/abs(c)/2/np.pi,abs(c)/nz,sh))
    P=[p for p in P if p[4]>3.]
    def tot(f,fd,dl=0,out=False):
        c,ch=gres(f,fd); pg=np.angle(c[1]-1j*c[2])/2/np.pi; o=[]
        for sc,tm,ph,ep,sn,sh in P: m_=f*tm+.5*fd*tm*tm; d=(m_+ (pg) - ph); d=dl-(d-round(d)); 
        # observed minus model phase
        o=[((ph-(f*tm+.5*fd*tm*tm)-pg-dl+.5)%1-.5,ep) for sc,tm,ph,ep,sn,sh in P]
        return (ch/j2+sum((a_/b_)**2 for a_,b_ in o),o,ch/j2) if out else ch/j2+sum((a_/b_)**2 for a_,b_ in o)
    res={}
    for lab,FD in(('steady',[0.]),('changing',np.linspace(-3e-7,3e-7,241)*(f0/40))):
        best=(1e99,)
        for fd in FD:
            for f in np.linspace(f0-1.5e-4,f0+1.5e-4,301):
                v=tot(f,fd); 
                if v<best[0]: best=(v,f,fd)
        res[lab]=best
    v,f,fd=res['changing']; FD=np.linspace(-3e-7,3e-7,241)*(f0/40); pr=np.array([min(tot(q,x) for q in np.linspace(f-6e-5,f+6e-5,61)) for x in FD]); ok=pr<v+1; ok4=pr<v+4
    print(f"== {r['wd']} beat {1440/f0:.4f} min, Gaia points {len(t)}, middle {T0:.1f}"); print('  Gaia-only clock, TESS early(-)/late(+) in beats:',[(p[0],'%.3f+-%.3f'%o,'sn%.1f'%p[4],'shift %.0f s'%p[5]) for p,o in zip(P,tot(f0,0,out=True)[1])])
    print('  steady: chi2 %.1f  changing: chi2 %.1f  difference %.1f'%(res['steady'][0],v,res['steady'][0]-v),'(points %d+%d)'%(len(t),len(P))); print('  left over steady',['%.3f'%o[0] for o in tot(*res['steady'][1:],out=True)[1]],'changing',['%.3f'%o[0] for o in tot(f,fd,out=True)[1]])
    sfd=(FD[ok].max()-FD[ok].min())/2; print('  dP/dt = %.2e +- %.1e s/s; f/fdot = %.2f million years; other valleys within 4: %s'%(-fd/f**2,max(sfd,(FD[1]-FD[0])/2)/f**2,f/fd/365.25/1e6 if fd else 9e9,[round(-x/f**2*1e11,1) for x in FD[ok4]][:12]))
if __name__=='__main__': run(sys.argv[1])
