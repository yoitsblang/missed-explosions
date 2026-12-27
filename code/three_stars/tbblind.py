# honest hold-out: whole search from random starts with nothing later than CUT. python tbblind.py <cut> <seed> <minutes>
import sys
cut=float(sys.argv[1]);seed=int(sys.argv[2]);tl=float(sys.argv[3])*60
import tbf
from tbf import *
# only what was recorded before the cut: dips of the pair, passages, light curves
m=O[:,2]<cut
tbf.O=O=O[m];tbf.Te=Te[m];tbf.sT=sT[m];tbf.dep=dep[m];tbf.sd_=sd_[m];q=PA<cut;tbf.PA=PA[q];tbf.BEH=BEH[q];tbf.allT=np.concatenate([tbf.Te,tbf.PA]);tbf.o=np.argsort(tbf.allT)
C2=[c for c in C if c[1].mean()<cut];X2=X[X[:,0]<cut];F2=Fit(C2,X2);rng=np.random.default_rng(seed);t0=time.time();res=[]
print('dips',len(tbf.Te),'passages',tbf.PA,'pieces',len(C2),'ztf',len(X2),flush=True)
while time.time()-t0<tl:
    v=draw(rng)
    if cut<60470: v[18]=60471.3+rng.normal()*2.   # June 2024 not yet seen: only Gaia's orbit
    try:
        f1=lambda u:s1(np.concatenate([v[:11],[v[11]+u[0]*.01,v[12]+u[1]*.02],v[13:17],[v[17]+u[2]*.3,v[18]+u[3]*.5],v[19:]]))
        g=least_squares(f1,np.zeros(4),diff_step=1e-3,loss='soft_l1',max_nfev=25);u=g.x;v[11]+=u[0]*.01;v[12]+=u[1]*.02;v[17]+=u[2]*.3;v[18]+=u[3]*.5
        g=least_squares(lambda u:s1(v+u*SD),np.zeros(22),diff_step=1e-3,loss='soft_l1',max_nfev=40);v1=v+g.x*SD;c1=2*g.cost
        if c1>260: print('s1 %.0f'%c1,round(time.time()-t0),flush=True);continue
        for r in range(4):
            g=least_squares(lambda u:F2.res(v1+u*SD),np.zeros(22),diff_step=1e-3,max_nfev=25);d=(F2.res(v1)**2).sum()-2*g.cost;v1=v1+g.x*SD
            if d<1: break
    except Exception as ex: print('x',str(ex)[:60],flush=True);continue
    res.append((2*g.cost,v1));print('s1 %.0f s2 %.1f'%(c1,2*g.cost),round(time.time()-t0),dict(zip(NM,[round(float(z),4) for z in v1])),flush=True);np.savez(f'tbblind_{int(cut)}_{seed}.npz',c=[r[0] for r in res],v=[r[1] for r in res])
print('END')
