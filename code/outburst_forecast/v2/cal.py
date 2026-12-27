# calibration of version 2; folds by star (all numbers of a star together); limits of the chances learned in the training part only
import json,zlib,numpy as np,glob
X=sum((json.load(open(f)) for f in sorted(glob.glob('bt_*.json'))),[]);G={g['o']:g for g in json.load(open('groups.json'))}
import clean;BAD=clean.bad();X=[x for x in X if x[0] not in BAD]
o=np.array([x[0] for x in X]);T,W=[np.array([x[k] for x in X]) for k in(1,2)];y,p0,p1,s,mu,nc,ph,age=[np.array([x[k] for x in X],float) for k in range(3,11)]
L=lambda p:np.log(np.clip(p,.01,.99)/(1-np.clip(p,.01,.99)))
def feat(p1,p0,s,mu,nc,ph,age): p1,p0,s,mu,nc,ph,age=map(np.atleast_1d,(p1,p0,s,mu,nc,ph,age));return np.stack([np.ones(len(s)),L(p1),L(p0),L(p1)*s,s,mu-3.5,(mu-3.5)**2,np.minimum(ph,6),np.log1p(nc),np.minimum(age,150)/60],1)
def logit(X,y,l=1.):
    w=np.zeros(X.shape[1])
    for k in range(40):
        p=1/(1+np.exp(-X@w));H=(X*(p*(1-p))[:,None]).T@X+l*np.eye(len(w));w+=np.linalg.solve(H,X.T@(y-p)-l*w)
    return w
sg=lambda z:1/(1+np.exp(-z))
def cap(q,y):
    """highest chance that the training part supports: mean outcome of the top 0.5 % (at least 100 cases)"""
    n=max(100,int(.005*len(q)));i=np.argsort(q)[-n:];return float(min(y[i].mean(),.97))
def train(F,B,Y,f):
    """weights, and the cap from an inner 5-fold run by star"""
    w=logit(F,Y);v=logit(B,Y);q=np.zeros(len(Y))
    for k in range(5): m=f==k;q[m]=sg(F[m]@logit(F[~m],Y[~m]))
    return w,v,cap(q,Y)
def apply(m,F,B): return np.minimum(sg(F@m[0]),m[2]),sg(B@m[1])
fold=np.array([zlib.crc32(q.encode())%5 for q in o]);inner=np.array([zlib.crc32((q+'i').encode())%5 for q in o])
F=feat(p1,p0,s,mu,nc,ph,age);B=np.stack([np.ones(len(y)),L(p0)],1)
if __name__=='__main__':
    print(len(X),'forecasts',len(set(o)),'stars; left out',len(BAD));M={};rng=np.random.default_rng(1)
    for w in(14,30):
        i=np.where(W==w)[0];Y=y[i];q=np.zeros(len(i));r=np.zeros(len(i))
        for k in range(5): a=fold[i]!=k;m=train(F[i][a],B[i][a],Y[a],inner[i][a]);q[~a],r[~a]=apply(m,F[i][~a],B[i][~a])
        D=(r-Y)**2-(q-Y)**2;st=np.array(sorted(set(o[i])));ix={a:j for j,a in enumerate(st)};j=np.array([ix[a] for a in o[i]]);sD=np.bincount(j,D);sR=np.bincount(j,(r-Y)**2);b=[]
        for _ in range(2000): c=np.bincount(rng.integers(0,len(st),len(st)),minlength=len(st));b.append((c*sD).sum()/(c*sR).sum())
        mon=[(t,D[T[i]==t].mean(),q[T[i]==t].sum(),Y[T[i]==t].sum(),(T[i]==t).sum()) for t in sorted(set(T[i])) if (T[i]==t).sum()>=150];R=np.array([m[3]/m[2] for m in mon])
        print(f'\n{w} d: n {len(i)} stars {len(st)} happened {Y.mean():.3f} | Brier mean {np.mean((Y-Y.mean())**2):.4f} rate {np.mean((r-Y)**2):.4f} renewal raw {np.mean((p1[i]-Y)**2):.4f} final {np.mean((q-Y)**2):.4f} | gain {D.sum()/((r-Y)**2).sum():+.4f} (95 % by star {np.percentile(b,2.5):+.4f} {np.percentile(b,97.5):+.4f}); months better {sum(m[1]>0 for m in mon)} of {len(mon)}; seen/forecast per month 5-50-95 %: {np.percentile(R,[5,50,95]).round(2)}')
        for a in np.arange(0,1,.1):
            m=(q>=a)&(q<a+.1)
            if m.sum(): print(f'   {a:.1f} n{m.sum():6d} said {q[m].mean():.3f} was {Y[m].mean():.3f}')
        # new stars AND new time: train up to 60900-w, test later, other folds
        t=T[i];late=t>=60900;ql=np.full(len(i),np.nan);rl=ql.copy()
        for k in range(5): a=(fold[i]!=k)&(t<60900-w);b2=(fold[i]==k)&late;m=train(F[i][a],B[i][a],Y[a],inner[i][a]);ql[b2],rl[b2]=apply(m,F[i][b2],B[i][b2])
        d=(rl-Y)[late]**2-(ql-Y)[late]**2;jl=j[late];sD=np.bincount(jl,d,len(st));sR=np.bincount(jl,(rl-Y)[late]**2,len(st));b=[]
        for _ in range(2000): c=np.bincount(rng.integers(0,len(st),len(st)),minlength=len(st));b.append((c*sD).sum()/(c*sR).sum())
        print(f'   new stars and later than MJD 60900: n {late.sum()} gain {d.sum()/((rl-Y)[late]**2).sum():+.4f} (95 % {np.percentile(b,2.5):+.4f} {np.percentile(b,97.5):+.4f}) said {ql[late].mean():.3f} was {Y[late].mean():.3f}')
        for lo,hi in((0,.2),(.2,.35),(.35,.6),(.6,3)):
            m=(s[i]>=lo)&(s[i]<hi)&(nc[i]>=5)
            if m.sum()>50: print(f'     spread {lo}-{hi}: n{m.sum()} stars {len(set(o[i][m]))} gain {D[m].sum()/((r-Y)[m]**2).sum():+.3f}')
        w0,v0,c0=train(F[i],B[i],Y,inner[i]);M[w]=(w0.tolist(),v0.tolist(),c0);print('   cap',round(c0,3));np.savez(f'cv_{w}.npz',q=q,r=r,Y=Y,T=T[i],o=o[i])
    json.dump(M,open('model.json','w'))
    D=sum((json.load(open(f)) for f in sorted(glob.glob('btd_*.json'))),[]);D=[d for d in D if d[0] not in BAD]
    for k in(1.,1.2,1.4,1.6,1.8):
        for sm in(.2,.24,.28):
            Q=[d for d in D if d[9]==k and d[7]<=sm]
            if not Q: continue
            S,a,m,b,P,t=[np.array([d[z] for d in Q]) for z in(2,3,4,5,6,1)];sh=[]
            for u in range(200): c=rng.random(len(Q))*P+t;sh.append(np.mean((c>=a)&(c<=b)))
            print(f'dates factor {k} spread<={sm}: n {len(Q)} stars {len(set(d[0] for d in Q))} inside {np.mean((S>=a)&(S<=b)):.3f} early {np.mean(S<a):.3f} late {np.mean(S>b):.3f} width {np.median(b-a):.1f} d = {np.median((b-a)/P):.2f} of a gap; random date inside {np.mean(sh):.3f}; median miss {np.median(np.minimum(abs(S-m),99)):.1f} d')
