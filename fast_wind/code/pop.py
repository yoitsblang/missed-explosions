# noise from the whole population instead of from the same pair: scatter of box changes against photon noise, per width, forest and red side
from w3 import *
def line_free(lam_c): 
    g=np.ones(len(lam_c),bool)
    for a,b in LINES: g&=~((lam_c>a-8)&(lam_c<b+8))
    return g
if __name__=='__main__':
    I,Q,E_,U,B=sets(); C,g=calib(I,Q,U); np.savez('cal.npz',C=C); P=[[[] for _ in range(2)] for _ in range(4)]
    for n,i in enumerate(I):
        if S[i,7]>0: continue                       # known slow winds left out of the noise model
        q,e,u,m,lam=prep(i,Q[n],E_[n],U[n],C[g[n]]); X,G,T,A=scan1(q.astype('f8'),e.astype('f8'),u,m,WD)
        for k in range(4):
            c=np.sqrt(lam*lam[np.minimum(np.arange(M)+WD[k]-1,M-1)]); ok=np.isfinite(X[k])&line_free(c); st=max(WD[k]//2,2)
            for f,s in ((0,c<1216),(1,c>=1216)):
                j=np.where(ok&s)[0][::st]; P[k][f].append(np.c_[T[k][j],X[k][j]])
    TAB={}
    for k in range(4):
        for f in (0,1):
            a=np.concatenate(P[k][f]); ed=np.quantile(a[:,0],np.linspace(0,1,13)); x=[];y=[];p99=[]
            for lo,hi in zip(ed[:-1],ed[1:]):
                s=(a[:,0]>=lo)&(a[:,0]<=hi); x.append(np.median(a[s,0])); y.append(1.48*np.median(abs(a[s,1]-np.median(a[s,1])))); p99.append(np.quantile(abs(a[s,1]),.99))
            TAB[f'{k}{f}']=np.array([x,y,p99]); print('width',WD[k],'forest' if f==0 else 'red',len(a)); print('   photon ',np.round(x,3)); print('   scatter',np.round(y,3)); print('   99%/scatter',np.round(np.array(p99)/y,1))
    np.savez('pop.npz',**TAB)
