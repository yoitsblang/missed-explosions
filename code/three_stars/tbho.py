# hold-out: fit only data before CUT, from kicked starts, then predict what came after. python tbho.py <cut> <kicks>
from tbf import *
cut=float(sys.argv[1]);z=np.load('tbm_1.npz');vb=z['best'];C2=[c for c in C if c[1].mean()<cut];F2=Fit(C2,X[X[:,0]<cut]);rng=np.random.default_rng(4);print('pieces',len(C2),'of',len(C),'ztf',(X[:,0]<cut).sum(),'of',len(X),flush=True);sol=[]
print("cost of the all-data solution on the early data",round((F2.res(vb)**2).sum(),1))
for q in range(int(sys.argv[2])):
    v=vb+rng.normal(size=22)*SD*(0. if q==0 else .06 if q==1 else .15)
    for r in range(5):
        g=least_squares(lambda u:F2.res(v+u*SD),np.zeros(22),diff_step=1e-3,max_nfev=25);d=(F2.res(v)**2).sum()-2*g.cost;v=v+g.x*SD
        if d<1: break
    sol.append((2*g.cost,v));cov=np.linalg.pinv(g.jac.T@g.jac+1e-3*np.eye(22));print('kick',q,'cost',round(2*g.cost,1),'P %.4f t1 %.3f Oin %.3f cin %.4f'%(v[17],v[18],v[16],v[15]),flush=True);sol[-1]+=(cov,)
sol.sort(key=lambda s:s[0]);c,v,cov=sol[0];S=v+rng.multivariate_normal(np.zeros(22),cov,60)*SD
def ev(v,T):
    p=path(v,T);L=light(p,v[3:6],np.array([v[6],v[7],1-v[6]-v[7]]));s=np.minimum(np.hypot(*(p[:,0,:2]-p[:,2,:2]).T)-v[3],np.hypot(*(p[:,1,:2]-p[:,2,:2]).T)-v[4])-v[5];n=np.diff(np.r_[0,(s<0).astype(int),0]);return [(T[a+L[a:b].argmin()],1-L[a:b].min()) for a,b in zip(np.where(n==1)[0],np.where(n==-1)[0])]
T=np.arange(cut,61000,5/1440);R=ev(vb,T);Q=[ev(s,T) for s in S]
print('passage: from all data | predicted from data before',cut)
for t,d in R:
    m=np.array([min(q,key=lambda e:abs(e[0]-t)) for q in Q if q]);k=abs(m[:,0]-t)<1.2;m=m[k];print('%.3f %.1f %% | %.3f +- %.3f  %.1f +- %.1f %%  (%d of %d)  off by %.0f min'%(t,100*d,np.median(m[:,0]),m[:,0].std(),100*np.median(m[:,1]),100*m[:,1].std(),k.sum(),len(Q),(np.median(m[:,0])-t)*1440))
F.res(v);r,fu,mz,pr=F.res(v,True);i=0;tot=0;n=0;r0=F.res(vb)
for (x,t,f,m,co,kd) in fu:
    if t.mean()>=cut: tot+=(r[i:i+len(t)]**2).sum();n+=len(t)
    i+=len(t)
i=0;t0=0
for (x,t,f,m,co,kd) in fu:
    if t.mean()>=cut: t0+=(r0[i:i+len(t)]**2).sum()
    i+=len(t)
nul=0
for (x,t,f,sg,ex,pp,kd) in C:
    if t.mean()>=cut:
        u=(t-t.mean())/np.ptp(t);A=u[:,None]**np.arange(pp);co=np.linalg.lstsq(A,f,rcond=None)[0];q=(f-A@co)/sg;nul+=(9*np.log1p(q*q/9)).sum()
print('unseen TESS points',n,'cost with the prediction %.0f, with the fit to all data %.0f, with no eclipses at all %.0f'%(tot,t0,nul));k=X[:,0]>=cut
for a,b,cc,fi in zip(X[k,0],10**(-.4*X[k,1]),10**(-.4*mz[k]),X[k,3]):
    if cc<.98: print('ZTF unseen %.3f %s seen %.3f predicted %.3f'%(a,'gr'[int(fi)],b,cc))
