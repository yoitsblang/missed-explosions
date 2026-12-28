# is there another STEADY beat near the real one that fits Gaia and TESS together? whole range allowed by one TESS sector (+-0.12 per day)
src=open('brk.py').read().split("if mode=='box'")[0].replace("mode=sys.argv[1]","mode=''"); exec(src)
D={s:boxed(s,1) for s in SS}; X={}
for s,(tt,yy) in D.items():
    x=tt-T0; tm=x.mean(); q=np.arange(f0-4,f0+4,.05); q=q[abs(q-f0)>.2]; nz2=np.mean([abs((yy*np.exp(-2j*np.pi*v*(x-tm))).sum()*2/len(x))**2 for v in q])/2; X[s]=(x-tm,yy,tm,nz2)
F=np.arange(f0-.12,f0+.12,1.5e-5); w=1/e; best=[]
j=j2; S0=((y*w)**2).sum()
cS={s:np.array([(yy*np.exp(-2j*np.pi*f*x)).sum()*2/len(x) for f in np.arange(f0-.125,f0+.125,.002)]) for s,(x,yy,tm,n) in X.items()}; Fg=np.arange(f0-.125,f0+.125,.002)
out=np.zeros(len(F)); G_=np.zeros(len(F))
for i,f in enumerate(F):
    pg,ch=gch(f,0); c2=ch/j; G_[i]=c2
    # TESS: complex amplitude with free strength A>=0 per sector and the phase given by Gaia; loss = power not explained / noise
    for s,(x,yy,tm,n2) in X.items():
        k=np.interp(f,Fg,cS[s].real)+1j*np.interp(f,Fg,cS[s].imag); m=np.exp(2j*np.pi*(f*tm+pg)); a=max((k*np.conj(m)).real,0); pk=abs(cS[s]).max()**2; c2+=(pk-a*a)/n2
    out[i]=c2
# the changing beat on the same scale
fc,fd=None,None; bb=1e9
for g in np.linspace(-1e-7,3e-7,161):
    for f in np.linspace(f0-1.5e-4,f0+1.5e-4,121):
        pg,ch=gch(f,g); c2=ch/j
        if c2>bb: continue
        for s,(x,yy,tm,n2) in X.items():
            fl=f+g*tm; k=np.interp(fl,Fg,cS[s].real)+1j*np.interp(fl,Fg,cS[s].imag); m=np.exp(2j*np.pi*(f*tm+.5*g*tm*tm+pg)); a=max((k*np.conj(m)).real,0); c2+=(abs(cS[s]).max()**2-a*a)/n2
        if c2<bb: bb,fc,fd=c2,f,g
i=np.argsort(out)[:1]; print('changing beat: total %.1f (dP/dt %.2fe-11)'%(bb,-fd/fc**2*1e11)); o=out.copy()
for _ in range(6): k=int(o.argmin()); print('steady beat %.5f per day (offset %+.5f): total %.1f, Gaia part %.1f'%(F[k],F[k]-f0,o[k],G_[k])); o[abs(F-F[k])<6e-4]=1e9
