import json,numpy as np
X=json.load(open('bt3.json'));o=np.array([x[0] for x in X]);T=np.array([x[1] for x in X]);W=np.array([x[2] for x in X]);y=np.array([x[3] for x in X],float);p0=np.array([x[4] for x in X]);p1=np.array([x[5] for x in X]);s=np.array([x[6] for x in X]);mu=np.array([x[7] for x in X]);nc=np.array([x[8] for x in X]);ph=np.array([x[9] for x in X]);age=np.array([x[10] for x in X])
L=lambda p:np.log(np.clip(p,.01,.99)/(1-np.clip(p,.01,.99)))
def feat(i): return np.stack([np.ones(i.sum()),L(p1[i]),L(p0[i]),L(p1[i])*s[i],s[i],mu[i]-3.5,(mu[i]-3.5)**2,np.minimum(ph[i],6),np.log1p(nc[i]),np.minimum(age[i],60)/30],1)
def logit(X,y,l=1.):
    w=np.zeros(X.shape[1])
    for k in range(40):
        p=1/(1+np.exp(-X@w));H=(X*(p*(1-p))[:,None]).T@X+l*np.eye(len(w));w+=np.linalg.solve(H,X.T@(y-p)-l*w)
    return w
import zlib
fold=np.array([zlib.crc32(q.encode())%5 for q in o]);OUT={}
for w in(14,30):
    i=W==w;F=feat(i);Y=y[i];q=np.zeros(i.sum());q0=np.zeros(i.sum());f=fold[i];B0=np.stack([np.ones(i.sum()),L(p0[i])],1)
    for k in range(5):                                   # stars never seen in the fit
        q[f==k]=1/(1+np.exp(-F[f==k]@logit(F[f!=k],Y[f!=k])));q0[f==k]=1/(1+np.exp(-B0[f==k]@logit(B0[f!=k],Y[f!=k])))
    late=T[i]>=60900;ql=1/(1+np.exp(-F[late]@logit(F[~late],Y[~late])))                       # and time never seen
    Br=lambda p,m=slice(None):np.mean((p[m]-Y[m])**2)
    print(f'{w} d: n {i.sum()} stars {len(set(o[i]))} happened {Y.mean():.3f} | Brier: always-the-mean {Br(np.full(i.sum(),Y.mean())):.4f}, own average rate {Br(q0):.4f}, renewal raw {Br(p1[i]):.4f}, final {Br(q):.4f}; skill over own rate {1-Br(q)/Br(q0):+.3f}; later times: final {np.mean((ql-Y[late])**2):.4f} rate {Br(q0,late):.4f}')
    for a in np.arange(0,1,.1):
        m=(q>=a)&(q<a+.1); print(f'   {a:.1f} n{m.sum():6d} said {q[m].mean() if m.any() else 0:.3f} was {Y[m].mean() if m.any() else 0:.3f}')
    # which stars are really predictable: spread of intervals small
    for lo,hi in((0,.2),(.2,.35),(.35,.6),(.6,3)):
        m=(s[i]>=lo)&(s[i]<hi)&(nc[i]>=5); 
        if m.sum()>50: print(f'     spread of intervals {lo}-{hi}: n{m.sum()} stars {len(set(o[i][m]))} skill over own rate {1-Br(q,m)/Br(q0,m):+.3f}')
    OUT[w]=logit(F,Y).tolist()
json.dump(OUT,open('cal3.json','w'))
D=json.load(open('bt3d.json'));S=np.array([d[2] for d in D]);a,m,b=[np.array([d[k] for d in D]) for k in(3,4,5)];P=np.array([d[6] for d in D]);T0=np.array([d[1] for d in D])
print(f'dates: n {len(D)} stars {len(set(d[0] for d in D))} inside 80% range {np.mean((S>=a)&(S<=b)):.3f} early {np.mean(S<a):.3f} late {np.mean(S>b):.3f}; mean width {np.mean(b-a):.1f} d')
k=S<1e8;print('median miss, beats',np.median(np.abs(S[k]-m[k])/P[k]).round(3),'days',np.median(np.abs(S[k]-m[k])).round(1),'| same range width with random phase would catch',np.mean(np.minimum(1,(b-a)/P)).round(3))
