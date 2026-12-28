# fair false-alarm test: put a STEADY beat of the same strength and shape into the real noise (Gaia and TESS), measure how often it looks like a changing one. mode k = seed
src=open('brk.py').read().split("if mode=='box'")[0].replace("mode=sys.argv[1]","mode=''"); exec(src)
rng=np.random.default_rng(int(sys.argv[1])); D={s:boxed(s,1) for s in SS}
def X2(ph): return np.stack([np.ones(len(ph)),np.cos(ph),np.sin(ph),np.cos(2*ph),np.sin(2*ph)],1)
g=None; best=min(((gch(f,fd)[1],f,fd) for f in FF[::2] for fd in FD[::2])); _,fb,fdb=best; ph=2*np.pi*(fb*t+.5*fdb*t*t); c,*_=np.linalg.lstsq(X2(ph)/e[:,None],y/e,rcond=None); res=y-X2(ph)@c
N={}
for s,(tt,yy) in D.items():
    x=tt-T0; p=2*np.pi*(fb*x+.5*fdb*x*x); A=X2(p); q,*_=np.linalg.lstsq(A,yy,rcond=None); N[s]=(tt,yy-A@q,np.hypot(q[1],q[2]),np.hypot(q[3],q[4]))
FDs=FD[::4]; out=[]; t_=time.time(); real=None
while time.time()-t_<50:
    f1=f0+rng.uniform(-3,3); p=2*np.pi*f1*t+0; yy_=X2(p)@c+res[rng.permutation(len(res))]; Fg=np.linspace(f1-9e-5,f1+9e-5,61)
    P=[]
    for s,(tt,n,a1,a2) in N.items():
        x=tt-T0; tm=x.mean(); sh=rng.integers(200,len(n)-200); nn=np.roll(n,sh); ph0=np.arctan2(c[2],c[1]); ph1=np.arctan2(c[4],c[3]); z=nn+a1*np.cos(2*np.pi*f1*x-ph0)+a2*np.cos(4*np.pi*f1*x-ph1)
        k=(z*np.exp(-2j*np.pi*f1*(x-tm))).sum()*2/len(x); q=np.arange(f1-4,f1+4,.1); q=q[abs(q-f1)>.1]; nz=np.sqrt(np.mean([abs((z*np.exp(-2j*np.pi*v*(x-tm))).sum()*2/len(x))**2 for v in q])/2); P.append((s,tm,np.angle(k)/2/np.pi,min(nz/abs(k)/2/np.pi,.29)))
    G=[[gch(f,fd,t,yy_,e) for f in Fg] for fd in FDs]; jj=min(g[1] for g in G[10])/85.; tm=np.array([p[1] for p in P]); phs=np.array([p[2] for p in P]); ep=np.array([p[3] for p in P])
    C=np.array([min(g[1]/jj+((((phs-(f*tm+.5*fd*tm*tm)-g[0]+.5)%1-.5)/ep)**2).sum() for f,g in zip(Fg,GG)) for fd,GG in zip(FDs,G)]); out.append(C[10]-C.min())
np.save(f'inj_{sys.argv[1]}.npy',np.array(out)); print(len(out),'max %.1f'%max(out),'95%% %.1f'%np.percentile(out,95),'over 25:',sum(o>25 for o in out))
