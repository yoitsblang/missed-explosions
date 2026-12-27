# Test A judged by the protocol: every peak above 5 sigma, with the per-scan rule (on: >=2 in all three, off: <3 in all three); injections
import numpy as np,json,sys,os
from scipy.stats import gamma
from s1a import *
def pers(X,a,half,f0,sg,ids):
    v=[]
    for i in ids:
        s=0
        for t,q in enumerate(path(i,f0,sg)): s=s+X[i][t,np.clip(a+int(np.floor(q+half+.5)),0,N-1)]
        v.append(s/4)
    return np.array(v)
def search(X,f0,sg,on=(0,2,4),off=(1,3,5),cut=5.0):
    L=[]
    for half in(0.,.5):
        z=stack(X,on,f0,sg,half);k=np.where(z>cut)[0]
        if len(k): v=pers(X,k,half,f0,sg,on);w=pers(X,k,half,f0,sg,off);L.append(np.column_stack([k,np.full(len(k),half),z[k],v.T,w.T]))
    L=np.concatenate(L) if L else np.zeros((0,9));ok=(L[:,3:6]>=2).all(1)&(L[:,6:9]<3).all(1);return L,ok
K=48*51;TR=2*14*N;thr=(gamma.isf(.05/TR,K)-K)/np.sqrt(K)
if __name__=='__main__':
    print('noise threshold',round(thr,2)); O=json.load(open('s1b.json')) if os.path.exists('s1b.json') else {}
    for ch in map(int,sys.argv[1:]):
        X=[norm(np.load(f'npy/gj{i}_{ch}.npy'),ch*N) for i in range(6)];f0=M[0]['fch1']+M[0]['foff']*(ch+.5)*N;r={}
        for nm,sg,on,off in(('star',1,(0,2,4),(1,3,5)),('mirror',-1,(0,2,4),(1,3,5)),('still',0,(0,2,4),(1,3,5)),('sky',1,(1,3,5),(0,2,4)),('skymirror',-1,(1,3,5),(0,2,4))):
            L,ok=search(X,f0,sg,on,off);r[nm]=dict(n=len(L),npass=int(ok.sum()),top=[[round(M[0]['fch1']+M[0]['foff']*(ch*N+l[0]),6)]+[round(float(x),2) for x in l[2:]] for l in L[ok][np.argsort(-L[ok][:,2])][:6]])
        # injections: 60 per chunk, tone steady at the barycentre, total strength 4..14 sigma
        rng=np.random.default_rng(ch);A=rng.uniform(3,14,60);P=rng.integers(5000,N-5000,60)+rng.random(60);Y=[x.copy() for x in X]
        for a,p in zip(A,P):
            for i in(0,2,4):
                s=path(i,f0,1);d=abs(s[1]-s[0]) 
                for t,q in enumerate(s):
                    c=p+q;e=np.linspace(c-d/2,c+d/2,21);u,cn=np.unique(np.floor(e+.5).astype(int),return_counts=True);Y[i][t,np.clip(u,0,N-1)]+=a/np.sqrt(48)*cn/21
        L,ok=search(Y,f0,1);G=L[ok&(L[:,2]>thr)];r['inj']=[[round(float(a),2),bool(len(G) and np.min(np.abs(G[:,0]-p))<=2)] for a,p in zip(A,P)]
        O[str(ch)]=r;json.dump(O,open('s1b.json','w'));print(ch,round(f0,2),{k:(v['n'],v['npass'],v['top'][:2]) for k,v in r.items() if k!='inj'},'found',sum(x[1] for x in r['inj']),flush=True)
