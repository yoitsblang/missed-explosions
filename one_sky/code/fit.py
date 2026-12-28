# SALT3 on Gaia G, BP, RP. fitone(phot, z, ebv, t0guess) with phot = list of (mjd, band, flux, err) in Vega-based flux units (zp 25)
import sncosmo,os,numpy as np,warnings; from scipy.optimize import minimize; warnings.filterwarnings('ignore')
sncosmo.conf.data_dir=os.path.abspath('sncache'); BN={'G':'gaia::g','BP':'gaia::gbp','RP':'gaia::grp','zg':'ztfg','zr':'ztfr'}
D=sncosmo.CCM89Dust(); M=sncosmo.Model(source='salt3',effects=[D],effect_names=['mw'],effect_frames=['obs']); VE=sncosmo.get_magsystem('vega')
B={k:sncosmo.get_bandpass(v) for k,v in BN.items()}; AB=sncosmo.get_magsystem('ab'); A2V={k:AB.zpbandflux(B[k])/VE.zpbandflux(B[k]) for k in('zg','zr')}      # AB flux -> flux with the Vega zero point
def model(p,z,ebv,t,b):
    M.set(z=z,t0=p[0],x0=10**p[1],x1=p[2],c=p[3],mwebv=ebv,mwr_v=3.1); return M.bandflux(b,t,zp=25.,zpsys='vega')
def cov(f,x,h):
    n=len(x); H=np.zeros((n,n)); f0=f(x)
    for i in range(n):
        for j in range(i,n):
            a=np.zeros(n); a[i]+=h[i]; b=np.zeros(n); b[j]+=h[j]; H[i,j]=H[j,i]=(f(x+a+b)-f(x+a-b)-f(x-a+b)+f(x-a-b))/(4*h[i]*h[j])
    return np.linalg.inv(H/2)
def fitone(P,z,ebv,t0,st0=12.,floor=.03,host=0.,x1p=(0.,1.),c0=.1,cm=0.):      # host>0: BP and RP each carry an unknown steady extra light (the galaxy), free with this many flux units (magnitude 25 = 1) in RP, 0.6 of it in BP
    t=np.array([p[0] for p in P]); b=np.array([BN[p[1]] for p in P]); f=np.array([p[2] for p in P],float); e=np.hypot(np.array([p[3] for p in P],float),floor*abs(f)); o=np.argsort(t); t,b,f,e=t[o],b[o],f[o],e[o]; g=b=='gaia::g'; best=None; W=[(k,1/e[k]**2,(host*{'gaia::gbp':.6,'gaia::grp':1.}[n])**2) for n in('gaia::gbp','gaia::grp') for k in [np.where(b==n)[0]] if host and len(k)]
    def chi(p):
        if abs(p[2])>4.5 or abs(p[3])>.6 or not -9<p[1]<0: return 1e9
        try: m=model(p,z,ebv,t,b)
        except Exception: return 1e9
        u=0.
        for k,w,h in W: q=((f[k]-m[k])*w).sum(); u+=q*q/(1/h+w.sum())
        return float(np.nansum(((f-m)/e)**2)-u+((p[2]-x1p[0])/x1p[1])**2+((p[3]-cm)/c0)**2+((p[0]-t0)/st0)**2)
    for d in(-6,4,14):
        p0=np.array([t0+d*min(1.,st0/6),-3.,x1p[0],cm]); m=model(p0,z,ebv,t,b); w=1/e**2; s=(f*m*w).sum()/(m*m*w).sum() if (m*m*w).sum()>0 else 0
        if s<=0: continue
        p0[1]+=np.log10(s); r=minimize(chi,p0,method='Nelder-Mead',options=dict(initial_simplex=np.array([p0,p0+[4,0,0,0],p0+[0,.08,0,0],p0+[0,0,.8,0],p0+[0,0,0,.08]]),maxiter=600,xatol=1e-3,fatol=1e-3))
        if best is None or r.fun<best.fun: best=r
    if best is None: return None
    try: C=cov(chi,best.x,np.array([.3,.004,.08,.008]))
    except Exception: return None
    if not np.all(np.isfinite(C)) or np.any(np.diag(C)<=0): return None
    p=best.x; return dict(t0=p[0],mB=-2.5*p[1]+10.5,x1=p[2],c=p[3],cov=C.tolist(),chi=best.fun,n=len(f),ph=[round(float(x),1) for x in sorted(set(np.round((t-p[0])/(1+z),0)))])
if __name__=='__main__':
    import time; rng=np.random.default_rng(1); T=time.time(); R=[]; H=[]
    for k in range(40):
        z=rng.uniform(.02,.08); x1=rng.normal(); c=rng.normal()*.08; t0=57800+rng.uniform(0,30); mu=5*np.log10(299792*z/70*(1+z/2))+25; mBt=mu-19.3-.14*x1+3.1*c+rng.normal()*.12; lx0=-(mBt-10.5)/2.5; ns=rng.choice([2,3,4],p=[.4,.4,.2]); ts=np.sort(57800+rng.uniform(5,20)+np.cumsum(rng.uniform(18,32,ns))-20); P=[]
        for t in ts:
            for bn in('G','BP','RP'):
                m=float(model([t0,lx0,x1,c],z,.05,np.array([t]),np.array([BN[bn]]))[0]); e=max(.01*m,(.6 if bn=='G' else 2.5)); P.append((t,bn,m+rng.normal()*e,e))
        r=fitone(P,z,.05,t0-15+rng.normal()*5)
        if r: d=(r['mB']+.14*r['x1']-3.1*r['c'])-(mBt+.14*x1-3.1*c); R.append(d); H.append((ns,round(d,2)))
    R=np.array(R); print('fits',len(R),'time per fit %.2f'%((time.time()-T)/40),'bias %.3f'%np.median(R),'scatter (robust) %.3f'%(1.483*np.median(abs(R-np.median(R))))); print(H)
