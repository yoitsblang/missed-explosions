import re,subprocess,numpy as np,sys; sys.path.insert(0,'.')
from two_light import G
W=[(.4775,.12),(.642,.12),(.926,.14)]
def col(T,z): g,y=T; return [-2.5*np.log10(np.trapezoid(y[k],np.log(g[k]))/np.trapezoid(np.ones(k.sum()),np.log(g[k]))) for l,w in W for k in [(g*(1+z)>l-w/2)&(g*(1+z)<l+w/2)]]
m=np.array(eval(sys.argv[1])); m=m-m[1]; m=m-np.array([3.21-2.165,0,1.211-2.165])*.015
best=[]
for n,T in G.items():
    for z in np.arange(.05,1.2,.01): c=np.array(col(T,z)); d=(m-(c-c[1])); s=np.array([.25,1,.08]); best.append((((d/s)**2).sum(),round(z,2),n))
b=min(best); al=[z for c,z,n in best if c<b[0]+1]; print('J1344 colours',m.round(2),'z',b,min(al),max(al))
