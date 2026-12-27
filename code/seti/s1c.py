# Test B: every drift from -20 to +20 Hz/s in every scan, with bins that grow with the drift (smearing); events = three star scans on one smooth path
import numpy as np,json,sys,os
from s1a import M,N,norm,CO
DF=abs(M[0]['foff']*1e6);TS=M[0]['tsamp'];SG=np.sign(M[0]['foff']);T0=[(m['tstart']-M[0]['tstart'])*86400 for m in M]
from numba import njit
@njit(fastmath=True)
def tree(Y,S,U):                                                       # sum along a slanted line, every sample cut in U pieces so that the smear is followed
    nt,n=Y.shape;z=np.zeros(n,np.float32)
    for t in range(nt):
        for u in range(U):
            o=int(np.floor((t+(u+.5)/U)/nt*S+.5));a=max(0,-o);e=min(n,n-o)
            for i in range(a,e): z[i]+=Y[t,i+o]
    return z
def hits(X,cut,U=4):                                                   # list of (chan at scan start [raw bins], drift Hz/s, snr, bin); bin = a quarter of the smear in one sample
    H=[];b=1;nt=X.shape[0]
    while b<=32:
        n=N//b;Y=X[:,:n*b].reshape(nt,n,b).sum(2)/np.float32(np.sqrt(b));Y=np.minimum(Y,1e4)
        lo=0 if b==1 else 32
        for S in range(-66,67):
            if abs(S)<lo: continue
            z=tree(Y,float(S),U);med=np.median(z[::7]);sd=1.4826*np.median(np.abs(z[::7]-med));k=np.where((z-med)/sd>cut)[0]
            if len(k)>4000: k=k[np.argsort(-z[k])[:4000]]
            for i in k: H.append((float((i+.5)*b),SG*S*b*DF/(nt*TS),float((z[i]-med)/sd),b))
        b*=2
    H=np.array(H).reshape(-1,4);H=H[np.argsort(-H[:,2])]
    keep=[];used={}
    for h in H:
        c=int((h[0]+SG*h[1]*nt*TS/2/DF)//64)
        if any(j in used for j in(c-1,c,c+1)): continue
        used[c]=1;keep.append(h)
        if len(keep)>=6000: break
    return np.array(keep).reshape(-1,4)
def link(A,B,C,ia,ib,ic):                                             # triplets on one smooth path
    E=[]
    if not(len(A) and len(B) and len(C)): return E
    ps=lambda h,h2,dt:h[0]+SG*(h[1]+h2[1])/2*dt/DF
    for a in A:
        p=a[0]+SG*(a[1]+B[:,1])/2*(T0[ib]-T0[ia])/DF;k=np.where((np.abs(p-B[:,0])<8*np.maximum(a[3],B[:,3])+6)&(np.abs(a[1]-B[:,1])<.8))[0]
        for j in k:
            b=B[j];p2=b[0]+SG*(b[1]+C[:,1])/2*(T0[ic]-T0[ib])/DF;m=np.where((np.abs(p2-C[:,0])<8*np.maximum(b[3],C[:,3])+6)&(np.abs(b[1]-C[:,1])<.8)&(np.abs(C[:,1]-2*b[1]+a[1])<1.3))[0]
            E+=[(a,b,C[q]) for q in m]
    return E
def clean(E,OFF,ion,ioff):                                           # nothing above 5 sigma on that path in the sky scans
    G=[]
    for e in E:
        ok=True;t=np.array([T0[i] for i in ion]);f=np.array([h[0] for h in e]);p=np.polyfit(t-t[0],f,2);w=max(h[3] for h in e);d=np.mean([h[1] for h in e])
        for i,H in zip(ioff,OFF):
            if len(H) and ((np.abs(np.polyval(p,T0[i]-t[0])-H[:,0])<5*w+8)&(np.abs(H[:,1]-d)<1.2)).any(): ok=False
        if ok: G.append(e)
    return G
def run(X,cut=10.):
    Hh=[hits(x,5.5) for x in X];hi=[h[h[:,2]>cut] for h in Hh];R={}
    for nm,on,off in(('star',(0,2,4),(1,3,5)),('sky',(1,3,5),(0,2,4))):
        E=link(*[hi[i] for i in on],*on);G=clean(E,[Hh[i] for i in off],on,off);R[nm]=(len(E),G)
    return Hh,hi,R
if __name__=='__main__':
    O=json.load(open('s1c.json')) if os.path.exists('s1c.json') else {}
    for ch in map(int,sys.argv[1:]):
        X=[norm(np.load(f'npy/gj{i}_{ch}.npy'),ch*N) for i in range(6)];Hh,hi,R=run(X);f=lambda c:round(M[0]['fch1']+M[0]['foff']*(ch*N+c),6)
        r=dict(hits=[len(h) for h in hi],**{k:dict(trip=v[0],clean=len(v[1]),ev=[[[f(h[0]),round(h[1],3),round(h[2],1),int(h[3])] for h in e] for e in v[1][:20]]) for k,v in R.items()})
        rng=np.random.default_rng(500+ch);Y=[x.copy() for x in X];J=[]                     # injections: 34 planet-like senders per chunk
        for q in range(34):
            d0=rng.uniform(-19,19);dd=rng.uniform(-.7,.7)/1800;a=rng.uniform(8,40);p0=rng.uniform(120000,N-120000);J.append((a,d0,p0))
            for i in(0,2,4):
                for t in range(16):
                    ta=T0[i]+t*TS;u=np.linspace(ta,ta+TS,200);c=p0+SG*(d0*u+dd*u*u/2)/DF;u1,cn=np.unique(np.floor(c).astype(int),return_counts=True);g=(u1>=0)&(u1<N);Y[i][t,u1[g]]+=a/4*np.sqrt(max(1,abs(d0)*TS/DF))*cn[g]/200
        _,_,Q=run(Y);ev=Q['star'][1];r['inj']=[[round(a,1),round(d,2),any(abs(e[0][0]-p)<10*e[0][3]+8 and abs(e[0][1]-d)<.6 for e in ev)] for a,d,p in J]
        O[str(ch)]=r;json.dump(O,open('s1c.json','w'));print(ch,r['hits'],{k:(r[k]['trip'],r[k]['clean'],r[k]['ev'][:2]) for k in('star','sky')},'found',sum(x[2] for x in r['inj']),'of 34',flush=True)
