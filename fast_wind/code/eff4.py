import numpy as np,glob
R=np.concatenate([np.load(f) for f in glob.glob('inj4_*.npy')]); print(len(R))
for nm,lo,hi in (('0.10-0.20c',.1,.2),('0.25-0.42c',.25,.43)):
    s=(R[:,3]>=lo)&(R[:,3]<hi); print(nm,'pairs of lines score>=5 (only where N V is in view) | single band >=6 sigma')
    for w in (2000,4000,8000,14000): print('  width',w,' '.join(f"{d:.2f}: {100*(R[g&(R[:,8]>0),6]>=5).mean():3.0f}% | {100*(R[g,7]>=6).mean():3.0f}%  " for d in (.1,.15,.2,.3,.4,.5) for g in [s&(R[:,5]==w)&(abs(R[:,4]-d)<.01)]))
