# how much dust? likelihood of the colours of the stars behind the disc for an extra dust screen E, control = stars 40-150" away; also with the same test on 300 random discs. red2.py <pre> <x0> <y0> <R>
import sys,io,contextlib,numpy as np
with contextlib.redirect_stdout(io.StringIO()): exec(open('red.py').read().split('# permutation')[0])
C=G-Z; k0=ok&(Z>14)&(Z<20.3)&(Ii>0); ctl=k0&(q>1.35*R)
def like(k,Es,cont):
    a,b,zc,cc=C[k],Z[k],Z[cont],C[cont]; out=[]
    for E in Es:
        u=a-E*2.02; w=b-E*1.217; d=np.exp(-.5*((u[:,None]-cc)/.08)**2-.5*((w[:,None]-zc)/.6)**2).sum(1)/len(cc)/(.08*.6*6.283); out.append(np.log(d+2e-3).sum())
    return np.array(out)
Es=np.arange(-.2,.61,.02); k=k0&(q<.85*R); L=like(k,Es,ctl); j=L.argmax(); g=Es[L>L.max()-.5]; g2=Es[L>L.max()-2]
print('stars',k.sum(),'best extra E(B-V) %.2f  1 sigma %.2f..%.2f  2 sigma %.2f..%.2f'%(Es[j],g.min(),g.max(),g2.min(),g2.max()),'ln L gain over none %.1f'%(L[j]-L[np.abs(Es).argmin()]))
rng=np.random.default_rng(3); B=[]
while len(B)<300:
    cx,cy=rng.uniform(-150,150,2)
    if np.hypot(cx-x0,cy-y0)<2*R: continue
    kk=k0&(np.hypot(x-cx,y-cy)<.85*R)
    if kk.sum()<8: continue
    l=like(kk,Es,ctl&~kk); B.append((Es[l.argmax()],l.max()-l[np.abs(Es).argmin()]))
B=np.array(B); print('random discs: E median %.2f, 16-84 %% %.2f..%.2f; share with E and gain as large: %.4f'%(np.median(B[:,0]),*np.percentile(B[:,0],[16,84]),np.mean((B[:,0]>=Es[j])&(B[:,1]>=L[j]-L[np.abs(Es).argmin()]))))
i=np.argsort(C[k]); print(' '.join('%.1f/%.2f'%(a,b) for a,b in zip(Z[k][i],C[k][i])))
