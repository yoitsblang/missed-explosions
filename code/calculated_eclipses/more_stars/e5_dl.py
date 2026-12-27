# E5: sector lists and TESS cutouts (2 h means only) for the one-orbit candidates. rules: E4_protocol.md, part E5
import json,os,time,sys,numpy as np
from ana import *
from tess import sectors,ORB,cut
from e4_q1 import win
o=load();g=geom(o);ix={int(i):k for k,i in enumerate(o['id'])};one=json.load(open('e4/one.json'));S={s['id']:s for s in json.load(open('ana_all.json'))};os.makedirs('e5',exist_ok=True)
def plan():
    W=[]
    for i in one:
        k=ix[i];P=o['period'][k];sP=o['period_error'][k];sec=sectors(i,o['ra'][k],o['dec'][k])
        if not sec: continue
        for j in(1,2):
            L=max(g[f'd{j}'][k],.3);E=[e for e in S[i]['ev'] if win(e[0],o,g,k,j)]
            if not E: continue
            N=[round((e[0]-T0-g[f't{j}'][k])/P) for e in E];n0=max(sorted(set(N)),key=N.count);E=[e for e,n in zip(E,N) if n==n0];m=max(E,key=lambda e:e[2])[0];E=[e for e in E if abs(e[0]-m)<L+.3];te=np.mean([e[0] for e in E]);C=[]
            for s in sorted(set(sec)):
                ob=[(a,b) for q,a,b in ORB if q==s]
                if not ob: continue
                a0,b0=ob[0][0],ob[-1][1]
                for n in range(int((a0-te)/P)-1,int((b0-te)/P)+2):
                    if n==0 and abs(te-(a0+b0)/2)>30: continue
                    t=te+n*P;h=2*abs(n)*sP+L/2+.2
                    if h>10: continue
                    c=sum(max(0,min(b,t+h)-max(a,t-h)) for a,b in ob)/(2*h)
                    if c>=.3: C.append(dict(id=i,kind=j,s=s,n=n,t=t,h=h,c=c,L=float(L),d=[(e[1],e[2]) for e in E],te=te))
            W+=sorted(C,key=lambda x:x['h'])[:4]
        time.sleep(.0)
    return W
if __name__=='__main__':
    W=plan();json.dump(W,open('e5/plan.json','w'),default=float);print('windows',len(W),'stars',len({w['id'] for w in W}),'cutouts',len({(w['id'],w['s']) for w in W}),flush=True)
    for z,(i,s) in enumerate(sorted({(w['id'],w['s']) for w in W})):
        f=f'e5/{i}_{s}.npz'
        if os.path.exists(f): continue
        k=ix[i]
        for a in range(3):
            try: t,F,q=cut(i,o['ra'][k],o['dec'][k],s);break
            except Exception as e: t=None;er=str(e)[:80];time.sleep(5*(a+1))
        if t is None: print(i,s,er,flush=True);continue
        ok=(q==0)&np.isfinite(t)&np.isfinite(F).all((1,2));t=t[ok];F=F[ok];b=np.floor(t*12);u,I=np.unique(b,return_inverse=True)
        if len(u)<30: np.savez_compressed(f,t=np.zeros(0),F=np.zeros((0,11,11)),n=np.zeros(0));continue
        M=np.array([np.median(F[I==x],0) for x in range(len(u))],np.float32);np.savez_compressed(f,t=np.array([t[I==x].mean() for x in range(len(u))]),F=M,n=np.bincount(I))
        os.remove(f'tc/{i}_{s}.npz')
        if z%20==0: print(z,flush=True)
        time.sleep(.5)
    print('END')
