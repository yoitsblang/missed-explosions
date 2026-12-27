# stars whose eclipses are seen in at least two orbits: exact period, next dates; same rule on shifted windows = false alarms
import json,sys,csv,numpy as np
from ana import *
def kind(ev,P,sP,tc,st,du):
    # ev: (t,filter,depth). returns best group: orbits, period, epoch, errors
    if len(ev)<2: return None
    x=np.array([e[0] for e in ev]);n=np.round((x-tc)/P);dt=x-tc-n*P;w=2*np.sqrt(st**2+(n*sP)**2)+du/2+.3;i=np.where(np.abs(dt)<w)[0]
    if len(set(n[i]))<2: return None
    best=None
    for a in i:
        for b in i:
            if n[b]<=n[a]: continue
            p=(x[b]-x[a])/(n[b]-n[a])
            if abs(p-P)>4*sP+du/(n[b]-n[a]): continue
            q=i[np.abs(x[i]-x[a]-p*(n[i]-n[a]))<du/2+.1];c=len(set(n[q]));k=(c,len(q),-abs(p-P))
            if best is None or k>best[0]: best=(k,q)
    if best is None or best[0][0]<2: return None
    q=best[1];s=max(du/4,.04);N=n[q];X=x[q];n0=np.round(N.mean());A=np.stack([np.ones(len(q)),N-n0],1);W=np.ones(len(q))/s**2;H=(A*W[:,None]).T@A;H[1,1]+=1/sP**2;v=(A*W[:,None]).T@X;v[1]+=P/sP**2
    # one common offset inside the eclipse is possible, so nights of one orbit do not average down
    for u in set(N): W[N==u]=1/(s**2*(N==u).sum())
    H=(A*W[:,None]).T@A;H[1,1]+=1/sP**2;v=(A*W[:,None]).T@X;v[1]+=P/sP**2;C=np.linalg.inv(H);z=C@v
    return dict(orb=best[0][0],T=z[0],P=z[1],eT=C[0,0]**.5,eP=C[1,1]**.5,c=C[0,1],n0=n0,idx=q.tolist(),off=(z[0]-tc-n0*P),soff=float(np.sqrt(st**2+(n0*sP)**2)),n=sorted(set(N.astype(int).tolist())))
def run(S,o,g,ix,sh=0.):
    R=[]
    for s in S:
        k=ix[s['id']];P=o['period'][k];ev=s['ev']
        if s['nl']<2 or not ev or s['nl']>.015*s['nt']+3+12*(g['d1'][k]>5): continue
        K=[kind(ev,P,o['period_error'][k],T0+g[f't{j}'][k]+sh*P,g['st'][k],max(g[f'd{j}'][k],.3)) for j in(1,2)]
        if any(K):
            used=set(sum([a['idx'] for a in K if a],[]));R.append((s,k,K,len(ev)-len(used)))
    return R
if __name__=='__main__':
    o=load();g=geom(o);ix={i:k for k,i in enumerate(o['id'])};S=json.load(open(sys.argv[1]));R=run(S,o,g,ix);E0={r[0]['id']:list(r[0]['ev']) for r in R};print(len(S),'stars, repeats:',len(R))
    if '-f' in sys.argv:
        for r in R:   # nights that belong to the real eclipses are taken out before shifting
            u=set(sum([a['idx'] for a in r[2] if a],[]));r[0]['ev']=[e for j,e in enumerate(r[0]['ev']) if j not in u]
        F=[len(run(S,o,g,ix,x)) for x in (.12,.18,.24,.31,.37,.43,.57,.63,.69,.76,.82,.88)];print('same rule with shifted windows:',F,'mean',np.mean(F))
    pull=[k['off']/k['soff'] for r in R for k in r[2] if k];print('Gaia date minus true date, in units of its error: n',len(pull),'median',np.median(pull).round(2),'spread',(1.4826*np.median(np.abs(np.array(pull)-np.median(pull)))).round(2),'beyond 2:',np.mean(np.abs(pull)>np.full(len(pull),2)).round(2))
    pp=[(k['P']-o['period'][r[1]])/o['period_error'][r[1]] for r in R for k in r[2] if k];print('period, same: spread',(1.4826*np.median(np.abs(pp))).round(2))
    json.dump([dict(id=r[0]['id'],K=r[2],nl=r[0]['nl'],nt=r[0]['nt'],ev=E0[r[0]['id']],other=r[3]) for r in R],open('fin.json','w'),default=float)
