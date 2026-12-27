# the recipe exactly as frozen, played through the past: out-of-fold chances + shift learned from the windows of the last year that were decided by then. same shift rule for the opponent
from cal import *
Lg=lambda p:np.log(p/(1-p));clip=lambda p:np.clip(p,.003,.997)
def shift(src,Y,t,w,T,N=365,lag=62):
    k=(t+w+lag<=T)&(t>=T-lag-w-N)
    if k.sum()<800: return None
    b=0.
    for _ in range(20): p=sg(Lg(clip(src[k]))+b);b+=(Y[k]-p).sum()/((p*(1-p)).sum()+20)
    return float(b)
def shifted(p,b): return sg(Lg(clip(p))+b)
if __name__=='__main__':
    SH={};rng=np.random.default_rng(2);C={}
    for w in(14,30):
        Z=np.load(f'cv_{w}.npz',allow_pickle=True);q,r,Y,t,o1=[Z[k] for k in('q','r','Y','T','o')];q2=np.full(len(q),np.nan);r2=q2.copy()
        for a in sorted(set(t)):
            bq,br=shift(q,Y,t,w,a),shift(r,Y,t,w,a)
            if bq is None: continue
            m=t==a;q2[m]=shifted(q[m],bq);r2[m]=shifted(r[m],br)
        SH[w]=(shift(q,Y,t,w,61402),shift(r,Y,t,w,61402))
        def show(name,m,q,r):
            D=(r-Y)**2-(q-Y)**2;st,j=np.unique(o1[m],return_inverse=True);sD=np.bincount(j,D[m]);sR=np.bincount(j,((r-Y)**2)[m]);ds=sorted(set(t[m]));dt=np.searchsorted(ds,t[m]);mD=np.bincount(dt,D[m]);mR=np.bincount(dt,((r-Y)**2)[m]);b1=[];b2=[]
            for _ in range(2000): c=np.bincount(rng.integers(0,len(st),len(st)),minlength=len(st));b1.append((c*sD).sum()/(c*sR).sum());c=np.bincount(rng.integers(0,len(ds),len(ds)),minlength=len(ds));b2.append((c*mD).sum()/(c*mR).sum())
            mon=[(D[t==a].mean(),Y[t==a].sum()/q[t==a].sum()) for a in ds if (t==a).sum()>=150];R=np.array([x[1] for x in mon])
            print(f'{w} d, {name}: n {m.sum()} stars {len(st)} dates {len(ds)} ({ds[0]} to {ds[-1]}) | Brier mean {np.mean((Y[m]-Y[m].mean())**2):.4f} rate {np.mean((r-Y)[m]**2):.4f} forecast {np.mean((q-Y)[m]**2):.4f} gain {mD.sum()/mR.sum():+.4f} (95 % by star {np.percentile(b1,2.5):+.4f} {np.percentile(b1,97.5):+.4f}; by date {np.percentile(b2,2.5):+.4f} {np.percentile(b2,97.5):+.4f}); better at {sum(x[0]>0 for x in mon)} of {len(mon)} dates; seen/said by date 5-50-95 % {np.percentile(R,[5,50,95]).round(2)} min {R.min():.2f} max {R.max():.2f}; said {q[m].mean():.3f} was {Y[m].mean():.3f}')
        show('all dates, no shift',np.ones(len(q),bool),q,r);m=np.isfinite(q2);show('same dates as next line, no shift',m,q,r);show('AS FROZEN (with shift)',m,q2,r2);show('AS FROZEN, last 14 months',m&(t>=60900),q2,r2);C[w]=(q2[m],r2[m],Y[m],t[m])
        for a in np.arange(0,1,.1):
            k=m&(q2>=a)&(q2<a+.1)
            if k.sum(): print(f'   {a:.1f} n{k.sum():6d} said {q2[k].mean():.3f} was {Y[k].mean():.3f}')
    print('shift for 28 December 2026',SH);json.dump(SH,open('shift.json','w'));np.savez('final.npz',**{f'{n}{w}':v for w in C for n,v in zip(('q','r','Y','T'),C[w])})
