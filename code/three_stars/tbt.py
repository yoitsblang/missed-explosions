# mid times of the pair's dips, month by month, first and second dip apart
from tb import *
C,X=load();P2=6.0531;T0=60469.56245;R=[]
from scipy.optimize import least_squares
def tr(x,t0,D,q): return np.clip((D/2-abs(x-t0))/(D/2*(1-q)),0,1)
for s in sorted({c[0] for c in C}):
    for par in(0,1):
        L=[(c[1]-T0-P2/2*np.round((c[1].mean()-T0)/(P2/2)),c[2],c[3]) for c in C if c[0]==s and not c[6] and int(np.round((c[1].mean()-T0)/(P2/2)))%2==par];nn=[c[1].mean() for c in C if c[0]==s and not c[6] and int(np.round((c[1].mean()-T0)/(P2/2)))%2==par]
        if not L: continue
        best=None
        for t0 in np.arange(-.15,.151,.004):
            c=0;num=den=0
            for x,f,sg in L:
                m=tr(x,t0,.2,.2);A=np.stack([np.ones_like(x),x,x*x],1);w=1/np.maximum(sg,1e-4);pr=np.eye(len(x))-A@np.linalg.pinv(A);mm=pr@m;ff=pr@f;num+=-(mm@ff)*w*w;den+=mm@mm*w*w;c+=ff@ff*w*w
            d=num/den;c-=num*num/den
            if best is None or c<best[0]: best=(c,t0,d,den**-.5)
            R_=best
        # error: depth/err -> crude
        c0,t0,d,ed=best;R.append((s,par,np.mean(nn),t0,d,ed));print('S%d dip %d n %d MJD %.0f  shift %.1f min  depth %.2f +- %.2f %%'%(s,par,len(L),np.mean(nn),t0*1440,d*100,ed*100))
np.save('tbt.npy',np.array(R))
