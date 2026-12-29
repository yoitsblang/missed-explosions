# galaxy marks (dust at 3.29 um, hydrogen at 1.876 um ...) inside the split spectrum. pah.py name zs zmin zmax
import sys,numpy as np; from two_light import *
def lam(x,r,l0,z,w): s=l0*(1+z)*np.hypot(1/r,w)/2.355; return np.exp(-.5*((x-l0*(1+z))/s)**2)
def fit(D,z,gl=True,E=(0,.3,.6)):
    x,f,e,r,QS,T,nm=D; dust=lambda T0,A:(T0[0],T0[1]*10**(-.4*A*1.39*np.clip(T0[0],.1,9)**-1.2))
    if not hasattr(fit,'TT'): fit.TT=[dust(G[g],A) for g in('Ell3','Ell7','S0','Sb') for A in E]
    GL=[obs(t,x,r,z) for t in fit.TT]; X=[lam(x,r,3.29,z,.013),lam(x,r,1.8756,z,.001),lam(x,r,.6565,z,.004)] if gl else []
    A=np.array(GL+QS+[T[:,i] for i in range(T.shape[1])]+X).T; c,rn=nnls(A/e[:,None],f/e,maxiter=20000); return rn**2,c,(A,len(GL),len(QS))
if __name__=='__main__':
    n,zs=sys.argv[1],float(sys.argv[2]); b0,D=run(n,zs,gal=False); x,f,e,r=D[:4]; Z=np.arange(float(sys.argv[3]),float(sys.argv[4]),.005); R=[]
    for z in Z: a=fit(D,z,False)[0]; b,c,_=fit(D,z,True); R.append((z,a,b,c[-3],c[-2],c[-1]))
    R=np.array(R); sc=max(1,R[:,2].min()/(len(x)-20)); print('scale',round(sc,2),'smooth best z %.3f chi2 %.0f'%(R[R[:,1].argmin(),0],R[:,1].min()),'| with marks best z %.3f chi2 %.0f'%(R[R[:,2].argmin(),0],R[:,2].min()))
    for k in range(0,len(R),2): z,a,b,p,h,ha=R[k]; print('z %.3f smooth +%.1f  with marks +%.1f  gain by marks %.1f  dust %.0f  Pa-a %.0f  Ha %.0f'%(z,(a-R[:,1].min())/sc,(b-R[:,2].min())/sc,(a-b)/sc,p,h,ha))
