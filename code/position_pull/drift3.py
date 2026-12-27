from drift import *
one=np.ones(len(A)); T=Y-2023; QM=np.array([(Q==q)*R for q in range(64)]).T
cx=rob(np.column_stack([one,QM,T,R*T]),X,8); cy=rob(np.column_stack([one,QM,T,R*T]),N,8)
_,ID=np.unique(np.round(ra*2000)+1e7*np.round(de*2000),return_inverse=True); rng=np.random.default_rng(3)
# both axes together: y = -pm*(b*(t-2023)+a) + R*(-pm)*(d*(t-2023)+c) + quarter term (east only)
Xq=X-QM@cx[1:65]; Nq=N-QM@cy[1:65]
def fit(j):
    y=np.concatenate([Xq[j],Nq[j]])*1000; p=-np.concatenate([pa[j],pd[j]]); t=np.concatenate([T[j]]*2); r=np.concatenate([R[j]]*2); ax=np.concatenate([np.ones(len(j)),np.zeros(len(j))])
    return rob(np.column_stack([p,p*t,p*t*r,r*ax,r*(1-ax),ax,1-ax]),y,8)
c=fit(np.arange(len(A))); u=np.unique(ID); ix={i:np.where(ID==i)[0] for i in u}; b=[]
for _ in range(12): b.append(fit(np.concatenate([ix[i] for i in rng.choice(u,len(u))])))
b=np.array(b); print('constants mas E,N',c[5:].round(1),b[:,5:].std(0).round(1),'plain: share %.2f ± %.2f, starts in %.1f ± %.1f'%(c[1],b[:,1].std(),2023-c[0]/c[1],(b[:,0]/b[:,1]).std()),' near core: share %.2f ± %.2f'%(c[2],b[:,2].std()))
