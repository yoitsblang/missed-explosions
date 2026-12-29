# fakes: a wind that appears in one of the two spectra (flat-bottomed band with soft edges in C IV and N V), run through the whole program. inj.py <seed> <number>
from w4 import *
rng=np.random.default_rng(int(sys.argv[1])); NN=int(sys.argv[2]); t0=time.time(); W=L0+np.arange(N)*D; cal=np.load('cal.npz')['C']; fs=sorted(glob.glob('sp/*.npz')); rows=[]
fs=[f for f in fs if time.time()-os.path.getmtime(f)>5]
def band(r0,lam0,dep,w):      # center ratio r0, width w km/s, soft edge 400 km/s
    x=(W-zl-np.log(lam0*r0))*C_; return 1-dep/(1+np.exp((abs(x)-w/2)/400))
per=max(NN//min(len(fs),8),1)
for f in rng.permutation(fs)[:8]:
    z=np.load(f); a={k:z[k] for k in z.files}
    for k in rng.choice(len(a['I']),min(per,len(a['I'])),replace=False):
        i=a['I'][k]; zl=np.log(1+DD['Z'][i]); b=rng.choice([rng.uniform(.1,.2),rng.uniform(.254,.42)]); r=np.sqrt((1-b)/(1+b)); dep=rng.choice([.1,.15,.2,.3,.4,.5]); w=rng.choice([2000,4000,8000,14000]); dn=min(dep*1.3,.9); ds=dep*.7; which=rng.integers(2)
        fac=band(r,LN['CIV'],dep,w)*band(r,LN['NV'],dn,w)*band(r,LN['SiIV'],ds,w); sf,df=a['sf'][k].copy(),a['df'][k].copy()
        if which: df=df*fac
        else: sf=sf*fac
        R=ratio(sf,a['sv'][k],df,a['dv'][k]); g=flat(*R[:3],DD['Z'][i])
        if g is None: rows.append((i,DD['Z'][i],S[i,6],b,dep,w,0,0,0,0)); continue
        q,e,u,m,lam=g; e=np.where(u,e,9e9); C0=cal[0 if S[i,4]<55000 else 1]; q,e,u,m,lam=prep(i,q,e,u,C0); X,G,TT,SG=box(q,e,u,m,lam)
        J=[t for t in joint(X,G,SG,m,SH["NV"],6)+joint(X,G,SG,m,SH["SiIV"],6) if abs(t[6]-b)<.012]; js=max([t[0] for t in J],default=0)
        K=single(X,G,SG,m); s=max([abs(t[5]) for t in K if abs(t[6]/(LN['CIV']*r)-1)<.012],default=0); lo=LN['CIV']*r*(1+DD['Z'][i]); ln=LN['NV']*r*(1+DD['Z'][i]); rows.append((i,DD['Z'][i],S[i,6],b,dep,w,js,s,ln>3800,lo<8900))
np.save(f'inj4_{sys.argv[1]}.npy',np.array(rows,float)); print(len(rows),round(time.time()-t0),'s')
