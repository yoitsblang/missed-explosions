# artificial strings put into the practice sky: which weights would have been seen?
import numpy as np,sys,time; from line import *; from twin import sig; from scipy.spatial import cKDTree; set_num_threads(2); rng=np.random.default_rng(11)
T={k:v for k,v in np.load('prac_twins.npz').items()}; Z=[np.load(f'pairs/{i:04d}.npz') for i in range(0,760,20)]
n255=sum(int(z['n']) for z in Z); area=103.8; H=sum(z['H'] for z in Z); mb=np.arange(16,25.6,.5)
print('objects per arcmin2 below 25.5',round(n255/area/3600,1),'by half magnitude',(H/area/3600).round(2))
o=np.load('inj.npz')['o']; f=o[:,2]==1; sm,sa,se,su=sig(o[:,0],np.where(f,o[:,3],24)); c=(o[:,4]/sm)**2+(o[:,5]/sa)**2+(o[:,6]/se)**2/2+(o[:,7]/su)**2; good=f&(c<6)
SS=np.array([.4,.5,.6,.8,1.,1.5,2.,3.]); ME=[(18,22.),(22,23.5),(23.5,24.5),(24.5,25.2)]; EF=np.array([[good[(o[:,0]==s)&(o[:,1]>a)&(o[:,1]<=b)].mean() for s in SS] for a,b in ME]); print('found and passed as twin:\n',EF.round(2))
PAE=np.array([[1.4826*np.median(abs(o[good&(o[:,0]==s)&(o[:,1]>a)&(o[:,1]<=b),9])) for s in SS] for a,b in ME])
LIST=lambda s:np.interp(s,[.35,.5,.75,.95,1.5,2,3],[.15,.35,.40,.6,.7,.85,.9])          # share of close pairs that the official list keeps as two (comp.py)
nm=np.array([H[(mb[:-1]>=a-.01)&(mb[:-1]<b-.25)].sum()/area/3600 for a,b in ME]); nm[3]=H[mb[:-1]>=24.5][0]/area/3600+.4*H[mb[:-1]>=25][0]/area/3600; print('galaxies per arcmin2 used',nm.round(1),nm.sum().round(1))
zg=np.linspace(.01,5,500); E=np.sqrt(.31*(1+zg)**3+.69); Dc=np.cumsum(1/E); med=[.35,.6,.85,1.0]    # middle distance of galaxies of these brightnesses
def zs(n,k): z0=med[k]/1.412; return z0*rng.gamma(2.,1.,n)**(1/1.5) if False else np.clip(z0*(rng.gamma(2.,1.,n))**(2/3),.02,4.9)
def make(d,zl,L,wig,ra0,de0):       # d: weight as angle x tilt (arcsec); L degrees; wig: bend (rms degrees of direction between points 1 deg apart, growing like l^0.15)
    st=.01; m=int(L/st); a=rng.uniform(0,2*np.pi)
    if wig>0:
        x=np.arange(m)*st; C=np.exp(-.5*0)*np.ones((m,m)); d2=(np.radians(wig)**2)*np.abs(x[:,None]-x[None])**.3; c0=d2.max(); K=(c0-d2/2); w,v=np.linalg.eigh(K); y=v@(np.sqrt(np.clip(w,0,None))*rng.normal(size=m)); y-=y.mean()
    else: y=np.zeros(m)
    an=a+y; X=np.cumsum(np.cos(an))*st; Y=np.cumsum(np.sin(an))*st; X-=X.mean(); Y-=Y.mean(); R=[]
    for k in range(4):
        N=rng.poisson(nm[k]*3600*d/3600*L); i=rng.integers(0,m,N); z=zs(N,k); r=np.where(z>zl,1-np.interp(zl,zg,Dc)/np.interp(z,zg,Dc),0); keep=rng.random(N)<r; i,s=i[keep],(d*r)[keep]       # strip as wide as the gap
        p=np.array([np.interp(q,SS,EF[k]) if q>=.36 else 0 for q in s])*LIST(s)*.9; keep=rng.random(len(s))<p; i,s=i[keep],s[keep]
        for q,g in zip(i,s): e=np.interp(g,SS,PAE[k]); R.append((X[q]+rng.uniform(-1,1)*g/7200,Y[q]+rng.uniform(-1,1)*g/7200,g,(-np.degrees(an[q])+rng.normal()*e*1.2)%180))      # gap direction (north through east) at right angles to the line
    R=np.array(R).reshape(-1,4); return ra0+R[:,0]/np.cos(np.radians(de0+R[:,1])),de0+R[:,1],R[:,2],R[:,3]
B=np.euler_gamma; TH=[]
import glob
T={k:v for k,v in np.load('full_twins.npz').items()}
for c in range(4):
    S=np.concatenate([np.load(f) for f in glob.glob(f'fscr{c}_*.npy')]); q=S.std(0)*np.sqrt(6)/np.pi; TH.append(S.mean(0)-B*q+q*np.log(64000))     # the frozen limits of the real look
TH=np.array(TH); u3=lambda ra,de:np.c_[np.cos(np.radians(de))*np.cos(np.radians(ra)),np.cos(np.radians(de))*np.sin(np.radians(ra)),np.sin(np.radians(de))]
KT=cKDTree(u3(T['ra'],T['dec'])); FI=np.nonzero(abs(T['dec'])<72)[0]
def seen(d,zl,L,wig,N=30):          # strings at random places of the survey; copies outside the observed area are lost
    h=0; nt=[]
    for _ in range(N):
        i0=FI[rng.integers(len(FI))]; p=(T['ra'][i0],T['dec'][i0]); a=make(d,zl,L,wig,*p); ra=a[0]%360
        if len(ra): g=KT.query_ball_point(u3(ra,a[1]),np.radians(5/60),return_length=True)>=4; a=[ra[g],a[1][g],a[2][g],a[3][g]]
        nt.append(len(a[0])); ok=False
        for c,(lo,hi) in enumerate(CL):
            i=(a[2]>=lo)&(a[2]<hi)
            if i.sum()<3: continue
            dr=abs((T['ra']-p[0]+180)%360-180)*np.cos(np.radians(p[1])); j=(T['s']>=lo)&(T['s']<hi)&(abs(T['dec']-p[1])<2.5)&(dr<2.5)
            u=search(np.r_[a[0][i],T['ra'][j]],np.r_[a[1][i],T['dec'][j]],np.r_[a[3][i],T['pa'][j]],np.arange(i.sum()))[:,:,0].max(0); ok|=(u>TH[c]).any()
        h+=ok
    return h/N,np.mean(nt),0
if __name__=='__main__':
    t0=time.time(); G=lambda d:d/206265/8/np.pi*1e7; jobs=[(w,z,L) for w in (0,3,10,20) for z in (.3,.8) for L in (1.5,)]+[(0,.3,.5),(0,.3,3.),(0,.8,3.)]; part,parts=int(sys.argv[1]),int(sys.argv[2]); rng=np.random.default_rng(100+part)
    for wig,zl,L in jobs[part::parts]:
        print(f'RES bend {wig} z {zl} length {L}: '+' '.join('%.2fe-7:%.2f(%.0f)'%((G(d),)+seen(d,zl,L,wig,60)[:2]) for d in (.6,.8,1.,1.3,1.7,2.5,4.)),round(time.time()-t0),flush=True)
