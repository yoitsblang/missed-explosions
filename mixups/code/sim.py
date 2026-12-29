import os; os.environ['OPENBLAS_NUM_THREADS']='2'
import numpy as np,sys,time; sys.path.insert(0,'.'); from pairs import P,PV; from scipy.stats import spearmanr
D=1e-3; t0=time.time(); a=np.load('avg.npz'); lw,fl=a['lw'],a['f']      # average quasar, ln wavelength and flux
X=np.arange(np.log(3650),np.log(10000),D); LZ=np.arange(np.log(1.05),np.log(6),D); n=len(X)
c=np.exp(-1.5*(lw-np.log(2000.))); y=fl/c; y/=np.median(y[(lw>np.log(2100))&(lw<np.log(2300))])
u=np.linspace(-1,1,n); B,_=np.linalg.qr(np.vander(u,5))
T=np.array([np.interp(X-z,lw,y) for z in LZ]).astype('f4'); T=T-(T@B)@B.T.astype('f4'); nr=np.linalg.norm(T,axis=1); U=(T/nr[:,None]).astype('f4')
h=np.load('zdist.npz'); zt=np.random.default_rng(3).choice(h['z'],120000,p=h['n']/h['n'].sum())+np.random.default_rng(4).uniform(0,.05,120000); it=np.clip(np.round((np.log1p(zt)-LZ[0])/D).astype(int),0,len(LZ)-1)
def run(s,N,seed):
    r=np.random.default_rng(seed); W=[]
    for k in range(0,N,4000):
        i=it[k:k+4000]; d=T[i]+s*r.standard_normal((len(i),n),dtype='f4'); W.append((d@U.T).argmax(1))
    return np.concatenate(W)
def wrong(s,N=8000): w=run(s,N,9); return (abs(LZ[w]-LZ[it[:N]])>.05).mean()
lo,hi=.02,3.
for k in range(9):
    m=(lo*hi)**.5; f=wrong(m); lo,hi=(m,hi) if f<.05 else (lo,m)
s=(lo*hi)**.5; w=run(s,len(it),11); lr=LZ[w]-LZ[it]; b=abs(lr)>.05; lr=lr[b]; print('noise %.3f wrong %.1f%% n %d'%(s,100*b.mean(),b.sum()),round(time.time()-t0),'s')
def cnt(v,wd=.006): d=abs(v[:,None]-PV); i=d.argmin(1); h=d.min(1)<wd; return np.bincount(i[h],minlength=len(P)),h.mean()
q=np.load('lr.npz'); cs,fs=cnt(lr); out=dict(sim=lr,z=LZ[it][b])
print('on a pair %.1f%%'%(100*fs))
for k in np.argsort(-cs)[:12]: print('  %5d true %s for %s (%.3f)'%(cs[k],P[k][1],P[k][2],np.exp(P[k][0])))
for nm in('pipe','qn','people'):
    cr,_=cnt(q[nm],.012 if nm=='people' else .006); u=(cr+cs)>0; r=spearmanr(cr[u],cs[u])[0]; g=np.random.default_rng(1); sh=[spearmanr(cr[u],g.permutation(cs[u]))[0] for _ in range(2000)]; print(nm,'pairs',u.sum(),'rank correlation %.2f'%r,'shuffled 95%%: %.2f'%np.percentile(sh,95),'p',np.mean(np.array(sh)>=r))
H=lambda v:np.histogram(v,np.arange(-1.6,1.61,.02))[0].astype(float)
for nm in('pipe','qn','people'): print('shape correlation',nm,round(np.corrcoef(np.sqrt(H(lr)),np.sqrt(H(q[nm])))[0,1],2))
np.savez('sim.npz',**out)
