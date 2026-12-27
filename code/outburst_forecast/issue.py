# how would past monthly issues have scored?
import numpy as np,json
import cal3 as c
for w in(14,30):
    i=c.W==w;F=c.feat(i);Y=c.y[i];f=c.fold[i];q=np.zeros(len(Y));q0=q.copy();B=np.stack([np.ones(len(Y)),c.L(c.p0[i])],1)
    for k in range(5): q[f==k]=1/(1+np.exp(-F[f==k]@c.logit(F[f!=k],Y[f!=k])));q0[f==k]=1/(1+np.exp(-B[f==k]@c.logit(B[f!=k],Y[f!=k])))
    if w==14: q=np.minimum(q,.75)
    T=c.T[i];g=(q0-Y)**2-(q-Y)**2;U=np.unique(T);G=np.array([[g[T==t].sum(),(T==t).sum(),Y[T==t].sum(),q[T==t].sum(),q0[T==t].sum()] for t in U]);G=G[G[:,1]>30];m=G[:,0]/G[:,1]
    print(w,'d: issues',len(G),'stars decided',np.percentile(G[:,1],[10,50,90]).round(0),'gain>0 in',(m>0).sum(),'mean gain',m.mean().round(4)); r=(G[:,2]/G[:,3]);print('   outbursts seen / expected per issue: 5,50,95 %',np.percentile(r,[5,50,95]).round(2),'rms',np.std(r).round(2))
    six=np.array([G[j:j+6,0].sum()/G[j:j+6,1].sum() for j in range(len(G)-5)]);print('   six issues in a row: gain>0 in',(six>0).mean().round(3),'range',six.min().round(4),six.max().round(4))
    mon=[(str(np.datetime64('1858-11-17')+np.timedelta64(int(t),'D')),int(a[1]),int(a[2]),round(a[3]),round(a[0]/a[1],4)) for t,a in zip(U,G)][:0]
    for t in U:
        d=str(np.datetime64('1858-11-17')+np.timedelta64(int(t),'D'))
        if d[5:7] in('12','01'): k=T==t;print('   ',d,'n',k.sum(),'seen',int(Y[k].sum()),'expected',round(q[k].sum()),'rate',round(q0[k].sum()),'gain',g[k].mean().round(4))
