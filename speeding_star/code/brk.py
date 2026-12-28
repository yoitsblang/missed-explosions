import sys; src=open('tim.py').read().split("if __name__=='__main__'")[0]; exec(src)
mode=sys.argv[1]; r=[x for x in L if x['wd'].startswith('WDJ081751')][0]; SS=[34,35,61,62,88,89]
def boxed(sc,h):
    f=f't5/raw_{sc}.npz'
    if not os.path.exists(f):
        for k in range(3):
            try: b=urllib.request.urlopen(urllib.request.Request(f"https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra={r['ra']:.5f}&dec={r['dec']:.5f}&y=11&x=11&units=px&sector={sc}",headers=UA),timeout=55).read(); break
            except Exception as e: time.sleep(3)
        d=fits.open(io.BytesIO(zipfile.ZipFile(io.BytesIO(b)).read(zipfile.ZipFile(io.BytesIO(b)).namelist()[0])))[1].data; np.savez_compressed(f,F=d['FLUX'].astype('f4'),t=d['TIME'],tc=d['TIMECORR'],q=d['QUALITY'])
    z=np.load(f); F,t,tc=z['F'].astype(float),z['t'],z['tc']; ok=np.isfinite(t)&np.isfinite(tc)&(z['q']==0)&np.isfinite(F).all((1,2)); F,t,tc=F[ok],t[ok],tc[ok]; raw=t-tc
    n=np.linspace(raw[0],raw[-1],40); c=Time(n+2457000,format='jd',scale='tdb',location=Gc).light_travel_time(SkyCoord(r['ra']*u.deg,r['dec']*u.deg)).to_value('day'); own=raw+np.interp(raw,n,c)
    md=np.median(F,0); low=md<np.percentile(md,30); bg=np.median(F[:,low],1); a=slice(5-h,6+h); y=F[:,a,a].sum((1,2))-(2*h+1)**2*bg; k=int(round(.12/np.median(np.diff(t)))); o=np.ones(k); hp=lambda y:y-np.convolve(y,o,'same')/np.convolve(np.ones(len(y)),o,'same')
    y=hp(y); sd=1.48*np.median(abs(y)); g=abs(y)<4*sd; return own[g]+56999.5,hp(y[g])
a=hl.bands(r['id'])['g']; t,y,e=a.T; t=t-1.550519768e-8*(t+2400000.5-2443144.5); T0=t.mean(); t=t-T0
def gch(f,fd,t=t,y=y,e=e):
    ph=2*np.pi*(f*t+.5*fd*t*t); X=np.stack([np.ones(len(t)),np.cos(ph),np.sin(ph),np.cos(2*ph),np.sin(2*ph)],1)/e[:,None]; c,*_=np.linalg.lstsq(X,y/e,rcond=None); return np.angle(c[1]-1j*c[2])/2/np.pi,((y/e-X@c)**2).sum()
def phases(D,f0):
    P=[]
    for sc,(tt,yy) in D.items():
        x=tt-T0; tm=x.mean(); c=(yy*np.exp(-2j*np.pi*f0*(x-tm))).sum()*2/len(x); q=np.arange(f0-4,f0+4,.05); q=q[abs(q-f0)>.1]; nz=np.sqrt(np.mean([abs((yy*np.exp(-2j*np.pi*v*(x-tm))).sum()*2/len(x))**2 for v in q])/2); P.append((sc,tm,np.angle(c)/2/np.pi,min(nz/abs(c)/2/np.pi,.29)))
    return P
f0=r['f']
for w in(3e-4,3e-5): F=np.linspace(f0-w,f0+w,401); f0=F[int(np.argmin([gch(f,0)[1] for f in F]))]
FD=np.linspace(-2.4e-7,2.4e-7,81); FF=np.linspace(f0-1.2e-4,f0+1.2e-4,161); GR=[[gch(f,fd) for f in FF] for fd in FD]; j2=gch(f0,0)[1]/85.
def fit(P):
    tm=np.array([p[1] for p in P]); ph=np.array([p[2] for p in P]); ep=np.array([p[3] for p in P]); C=np.array([[g[1]/j2+((((ph-(f*tm+.5*fd*tm*tm)-g[0]+.5)%1-.5)/ep)**2).sum() for f,g in zip(FF,G)] for fd,G in zip(FD,GR)]); pr=C.min(1); i=int(pr.argmin()); s0=pr[40]; ok=FD[pr<pr[i]+1]; s=max((ok.max()-ok.min())/2,3e-9)
    return 'steady %.1f changing %.1f diff %.1f dP/dt %.1fe-11 +- %.1f'%(s0,pr[i],s0-pr[i],-FD[i]/f0**2*1e11,s/f0**2*1e11)
if mode=='box':
    for h in(0,1,2):
        with T(3) as p: D=dict(zip(SS,p.map(lambda s:boxed(s,h),SS)))
        P=phases(D,f0); print('box',2*h+1,fit(P),[(p[0],round(float((p[2]-f0*p[1]-gch(f0,0)[0]+.5)%1-.5),3),round(float(p[3]),3)) for p in P],flush=True)
        if h==1:
            for out in([34],[35],[61],[62],[88],[89],[34,35],[61,62],[88,89]): print('   without',out,fit([p for p in P if p[0] not in out]),flush=True)
if mode=='gaia':
    P=[]; q=[g for g in GR]; pr=np.array([min(g[1]/j2 for g in G) for G in GR]); i=int(pr.argmin()); ok=FD[pr<pr[i]+1]; print('Gaia alone: steady %.1f best %.1f dP/dt %.1fe-11, range within 1: %.1f to %.1f'%(pr[40],pr[i],-FD[i]/f0**2*1e11,-ok.max()/f0**2*1e11,-ok.min()/f0**2*1e11))
    h=t<np.median(t)
    for lab,k in(('first',h),('second',~h)):
        ph,_=gch(f0,0,t[k],y[k],e[k]); B=[]; rng=np.random.default_rng(1); idx=np.where(k)[0]
        for _ in range(300): z=rng.choice(idx,len(idx)); B.append(gch(f0,0,t[z],y[z],e[z])[0])
        ref=gch(f0,0)[0]; B=(np.array(B)-ref+.5)%1-.5; print(lab,'half, middle day %.0f: early by %.3f +- %.3f'%(t[k].mean(),(ph-ref+.5)%1-.5,B.std()))
if mode=='false':
    D={s:boxed(s,1) for s in SS}; rng=np.random.default_rng(7); res=[]; 
    for _ in range(200):
        f1=f0+rng.uniform(-3,3); 
        if abs(f1-f0)<.05: continue
        FFx=np.linspace(f1-1.2e-4,f1+1.2e-4,81); P=phases(D,f1); tm=np.array([p[1] for p in P]); ph=np.array([p[2] for p in P]); ep=np.array([p[3] for p in P]); C=[]
        for fd in FD[::4]:
            m=1e9
            for f in FFx[::2]: g=gch(f,fd); m=min(m,g[1]/j2/8.5+((((ph-(f*tm+.5*fd*tm*tm)-g[0]+.5)%1-.5)/ep)**2).sum())
            C.append(m)
        res.append(C[10]-min(C))
    res=np.array(res); print('wrong beats',len(res),'largest difference %.1f, 95%% under %.1f'%(res.max(),np.percentile(res,95)))
