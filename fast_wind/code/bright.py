from ions import *
from scipy.stats import spearmanr,binomtest
r=np.concatenate([np.load(f)['r'] for f in sorted(glob.glob('m/*.npz'))]); BR={int(a):b for a,b in r}; x=np.log(np.array([b for b in BR.values() if b>0])); print('all pairs: median newer/older light',round(float(np.exp(np.nanmedian(x))),3),' spread',round(1.48*np.nanmedian(abs(x-np.nanmedian(x))),2)); m0=np.nanmedian(x); W=civ_only()
print('chosen by C IV alone: deeper in newer',sum(t[7]<0 for t,b in W.values()),' shallower',sum(t[7]>0 for t,b in W.values()))
for lo,hi in ((.01,.05),(.05,.1),(.1,.2),(.01,.2)):
    P=[(np.log(BR[i])-m0,t[7]) for i,(t,b) in W.items() if lo<=b<hi and BR.get(i,0)>0]; P=np.array(P); up=P[:,0]>0; a=(P[up,1]>0).sum(); c=(P[~up,1]>0).sum(); s=spearmanr(P[:,0],P[:,1]); print(lo,hi,len(P),f"brighter: gap shallower {a}/{up.sum()}  fainter: gap shallower {c}/{(~up).sum()}  rank corr {s[0]:+.2f} p={s[1]:.1e}")
