# is there a galaxy in front inside a SPHEREx spectrum? sum of (elliptical galaxy at zl) + (quasar at zs, two templates, free reddening) + free extra lines. two_light.py name zs
import sys,numpy as np; from zq import *; from scipy.ndimage import gaussian_filter1d
C=299792.458
def tpl(f):
    a=np.loadtxt('tpl/'+f); l,i=np.unique(a[:,0],return_index=True); a=a[i]; k=(a[:,0]>900)&(a[:,0]<9e4); l=a[k,0]*1e-4; y=a[k,1]*l*l; g=np.exp(np.arange(np.log(.09),np.log(9),.0008)); y=np.interp(g,l,y,left=0,right=0); return g,y/np.interp(1.,g,y)
def obs(T,x,r,z):       # template (f_nu) seen at redshift z through the filter of width 1/r
    g,y=T; out=np.zeros(len(x))
    for R0 in np.unique(r): s=1/R0/2.355/.0008; Y=gaussian_filter1d(y,s,mode='nearest'); k=r==R0; out[k]=np.interp(x[k],g*(1+z),Y)
    return out
G={n:tpl(n+'_A_0.sed') for n in('Ell1','Ell3','Ell5','Ell7','S0','Sa','Sb')}; Q=[tpl(f) for f in('pl_QSOH.sed','pl_TQSO1.sed')]
red=lambda T,E:(T[0],T[1]*10**(-.4*E*np.clip(1.39*(T[0]**-1.2)-.38,0,None)))      # dust like the small Magellanic cloud (Richards 2003: A=1.39 l^-1.2 E(B-V), minus grey rest)
def run(n,zs,zg=None,gal=True,ZL=np.arange(.02,1.36,.02)):
    x,f,e,r,b=load(n); k,s=clean(x,f,e,r); x,f,e,r=x[k],f[k],e[k]*s,r[k]; e=np.hypot(e,.02*f.mean()); T,nm=lines(x,r,zs); QS=[obs(red(q,E),x,r,zs) for q in Q for E in(0,.05,.1,.2,.35)]; best=[]
    for zl in (ZL if gal else [0]):
        for g in (G if gal else [None]):
            A=np.array(([obs(G[g],x,r,zl)] if gal else [])+QS+[T[:,i] for i in range(T.shape[1])]).T; c,rn=nnls(A/e[:,None],f/e,maxiter=9000); best.append((rn**2,zl,g,c))
    return best,(x,f,e,r,QS,T,nm)
if __name__=='__main__':
    n,zs=sys.argv[1],float(sys.argv[2]); b0,D=run(n,zs,gal=False); b,_=run(n,zs); x,f,e,r,QS,T,nm=D; print(n,'points',len(x),'quasar only chi2 %.0f'%b0[0][0]); b.sort(key=lambda t:t[0]); sc=b[0][0]/(len(x)-15)
    for t in b[:4]: print('  galaxy %s at z %.2f chi2 %.0f'%(t[2],t[1],t[0]))
    M={}; 
    for t in b: M[t[1]]=min(M.get(t[1],1e9),t[0])
    print('  allowed zl (delta 4):',[round(z,2) for z in sorted(M) if M[z]<b[0][0]+4*max(sc,1)],'gain over quasar only %.0f'%((b0[0][0]-b[0][0])/max(sc,1)))
    c=b[0][3]; g=obs(G[b[0][2]],x,r,b[0][1])*c[0]; q=sum(v*y for v,y in zip(c[1:1+len(QS)],QS)); L=T@c[1+len(QS):]
    for lo,hi,m in((.75,.9,'VIS end'),(.95,1.2,'Y'),(1.2,1.5,'J'),(1.6,2.,'H'),(2.1,2.4,'2.2'),(3.3,3.8,'3.5'),(4.2,4.9,'4.5')): k=(x>lo)&(x<hi); print('  %-8s total %.0f galaxy %.0f quasar %.0f extra lines %.0f'%(m,np.median(f[k]),np.median(g[k]),np.median(q[k]),np.median(L[k])))
    print('  extra lines',dict(zip(nm,c[1+len(QS):].round(0))),'quasar smooth light at H-alpha',round(float(np.interp(.6565*(1+zs),np.sort(x),q[np.argsort(x)])),0),' galaxy light there',round(float(np.interp(.6565*(1+zs),np.sort(x),g[np.argsort(x)])),0))
