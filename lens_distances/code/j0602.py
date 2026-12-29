import numpy as np,json; from two_light import *
n,zs='o_c0906_m436',2.92
b0,D=run(n,zs,gal=False); ZL=np.arange(.02,1.0,.01); b,_=run(n,zs,ZL=ZL); x,f,e,r,QS,T,nm=D; sc=max(1,min(t[0] for t in b)/(len(x)-15)); print('points',len(x),'quasar only chi2',round(b0[0][0]),'best',round(min(t[0] for t in b)),'scale',round(sc,2))
for g in G:
    B=sorted([t for t in b if t[2]==g],key=lambda t:t[0]); m=B[0][0]; al=[t[1] for t in B if t[0]<m+4*sc]; print('%-5s best z %.2f chi2 %.0f allowed %.2f-%.2f'%(g,B[0][1],m,min(al),max(al)))
# leave out pieces: does the answer hang on one part of the spectrum?
t=min(b,key=lambda t:t[0]); c=t[3]; g=obs(G[t[2]],x,r,t[1])*c[0]; q=sum(v*y for v,y in zip(c[1:1+len(QS)],QS)); L=T@c[1+len(QS):]
for lo,hi,m in((.75,.9,'.82'),(.95,1.2,'Y'),(1.2,1.5,'J'),(1.6,2.,'H'),(2.1,2.4,'2.2'),(3.3,3.8,'3.5'),(4.2,4.9,'4.5')): k=(x>lo)&(x<hi); print('  %-4s total %.0f galaxy %.0f quasar %.0f lines %.0f  leftover %.1f +- %.1f'%(m,np.median(f[k]),np.median(g[k]),np.median(q[k]),np.median(L[k]),np.median((f-g-q-L)[k]),1.25*np.std((f-g-q-L)[k])/k.sum()**.5))
import two_light as W; old=W.load
for name,cut in(('without > 3.8 um',lambda x:x<3.8),('without > 2.4 um',lambda x:x<2.4),('without < 1.1 um',lambda x:x>1.1),('odd points',None),('even points',None)):
    def ld(n,cut=cut,name=name):
        X=old(n); k=cut(X[0]) if cut else (np.arange(len(X[0]))%2==(name[0]=='o')); return tuple(a[k] for a in X)
    W.load=ld; B,_=W.run(n,zs,ZL=np.arange(.02,.9,.02)); m=min(B,key=lambda t:t[0]); al=[t[1] for t in B if t[0]<m[0]+4*max(1,m[0]/(len(_[0])-15))]; print(name,'z %.2f (%.2f-%.2f) %s'%(m[1],min(al),max(al),m[2]))
