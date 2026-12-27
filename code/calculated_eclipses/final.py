# final dates: ZTF exposures + TESS mid-eclipses + Gaia's period, one fit per star and kind of eclipse -> final.json
import json,sys,os,time,numpy as np
import fitx; from fitx import *
o=load();g=geom(o);ix={i:k for k,i in enumerate(o['id'])}
def tess_for(i,j,T,P,eT,eP,C1,C2):
    L=[]
    for c in C1.get(str(i),[]):
        if c['j']==j and min(c['cover'])>.25 and c['dep']>4*c['rms'] and c['D']<20: L.append((c['T'],max(c['e'],.004 if min(c['cover'])>.4 else .04),c['D'],c['dep'],c['s']))
    for h in (C2.get(str(i),{}).get('H') or []):
        if h[0]=='ERR' or not h[5]: continue
        c=h[5]
        if h[4]==j and min(c['cover'])>.4 and c['dep']>4*c['rms'] and c['dep']>.01 and c['dep']<1: L.append((c['T'],max(c['e'],.004),c['D'],c['dep'],h[0]))
    U=[]
    for x in sorted(L):
        if not U or x[0]-U[-1][0]>1: U.append(x)
    return U
def run(i,j,T,P,n0,eP,C,seed=1,N=24000):
    # C: list of TESS centres; returns samples of T (at orbit n0), P, lnD, q
    k=ix[i];P0,sP=o['period'][k],max(o['period_error'][k],1e-4);tc=T0+g[f't{j}'][k];st=max(g['st'][k],.05);du=max(g[f'd{j}'][k],.15);X=expo(json.load(open(f'lc/{i}.json')))
    if C: du=np.median([c[2] for c in C])
    if C:
        # start from TESS
        a=C[0][0];best=None
        cand=[P]
        for c in C[1:]:
            m=np.round((c[0]-a)/P0);cand+=[(c[0]-a)/(m+d) for d in(-1,0,1) if m+d>0]
        cand+= [P0+x*sP for x in np.linspace(-3,3,61)]
        for p in cand:
            if abs(p-P0)>4*sP: continue
            z=sum(((c[0]-a)/p-np.round((c[0]-a)/p))**2*(p/max(c[1],.02))**2 for c in C)
            ch=chi(X[np.abs((X[:,0]-a)-p*np.round((X[:,0]-a)/p))<max(4*du,3)+min(3*sP*30,40)] if False else X,a,p,du,.3,0,0)[0]+z+((p-P0)/sP)**2
            if best is None or ch<best[0]: best=(ch,p)
        P=best[1];n0=np.round((T-tc)/P0) if n0 is None else n0;m=np.round((a-T)/P);T=a-m*P;eP=min(eP,.02/max(1,abs(m))+1e-4 if len(C)>1 else eP)
    sT=.01 if C else max(du/3,.05);near=np.abs((X[:,0]-T)-P*np.round((X[:,0]-T)/P))<max(4*du,3)+min(4*sP*np.max(np.abs((X[:,0]-T)/P)),40);Y=X[near];rng=np.random.default_rng(seed)
    def lp(v):
        T_,P_,lD,q=v;D=np.exp(lD)
        if not(0<=q<.95 and .03<D<60): return -1e99,None
        c,dep=chi(Y,T_,P_,D,q,n0,T_);e=(T_-tc-n0*P_)/st;l=-.5*c-.5*((P_-P0)/sP)**2-.5*e*e/1.5
        for a,ea,Da,_,_ in C: r=(a-T_)/P_;l+=-.5*((r-np.round(r))*P_/np.hypot(ea,.003))**2-.5*((lD-np.log(Da))/.15)**2/len(C)
        if not C: l-=.5*((lD-np.log(du))/.7)**2
        return l,dep
    # wide grid first, so that every solution that fits is found; the chains start from all of them in proportion
    nmax=max(1,np.max(np.abs(np.round((Y[:,0]-T)/P0)))) if len(Y) else 1;evn=[c[0] for c in C]
    Ds=(np.array([1.]) if C else np.array([.4,.7,1.,1.6]))*du;gT=np.linspace(-.03,.03,5) if C else np.linspace(-1.1*du,1.1*du,23)
    st_=max(.08*du/nmax,1e-5);nP=int(min(401,2*np.ceil(3.2*sP/st_)+1));gP=np.linspace(P0-3.2*sP,P0+3.2*sP,nP) if len(C)<2 else np.linspace(P-4*eP,P+4*eP,41)
    G=[]
    for p in gP:
        for t in gT:
            t1=(C[0][0]-np.round((C[0][0]-T)/P)*p if C else T)+t
            for D in Ds:
                v=np.array([t1,p,np.log(D),.35]);G.append((lp(v)[0],v))
    lg=np.array([x[0] for x in G]);w=np.exp(np.clip((lg-lg.max())/2.5,-700,0));w/=w.sum();nc=20;I=rng.choice(len(G),nc,p=w);x=np.array([G[i][1] for i in I])+rng.normal(size=(nc,4))*np.array([.01*du,.2*(gP[1]-gP[0]),.1,.1]);x[:,3]=np.clip(x[:,3],.01,.9);L=[lp(v) for v in x];S=[];dd=[]
    for it in range(N//nc):
        for c in range(nc):
            a,b=rng.choice(nc,2,replace=False);ww=1. if it%4==0 else 2.38/8**.5*rng.uniform(.1,1.2);v=x[c]+ww*(x[a]-x[b])+rng.normal(size=4)*np.array([1e-4,1e-6,1e-3,1e-3]);l=lp(v)
            if np.log(rng.random())<l[0]-L[c][0]: x[c]=v;L[c]=l
        if it>N//nc*.4: S.append(x.copy());dd.append([l[1] for l in L])
    S=np.concatenate(S);dd=np.concatenate(dd);return S,dd,Y
if __name__=='__main__':
    F=json.load(open('fin.json'));C1=json.load(open('tcen.json'));C2=json.load(open('one.json'));out={};only=[int(a) for a in sys.argv[1:] if a.isdigit()];J=[]
    for s in F:
        for j,K in enumerate(s['K'],1):
            if K: J.append((s['id'],j,K['T'],K['P'],K['n0'],K['eP'],K['orb'],'ZTF'))
    for i,r in C2.items():
        for j in(1,2):
            E=[e for e in r['E'] if e[1]==j]
            if E and tess_for(int(i),j,0,0,0,0,{},C2): k=ix[int(i)];J.append((int(i),j,E[0][0],r['P'],np.round((E[0][0]-T0-g[f't{j}'][k])/r['P']),r['sP'],1,'ZTF1+TESS'))
    for i,j,T,P,n0,eP,orb,src in J:
        if only and i not in only: continue
        C=tess_for(i,j,T,P,0,0,C1,C2);t=time.time();S,dd,Y=run(i,j,T,P,n0,eP,C);S0,_,_=run(i,j,T,P,n0,eP,[]) if C and orb>1 else (None,None,None);k=ix[i];p=lambda a:np.percentile(a,[15.9,50,84.1])
        r=dict(id=i,j=j,src=src,orbZ=orb,nT=len(C),C=[[float(y) for y in c] for c in C],T=p(S[:,0]).tolist(),P=p(S[:,1]).tolist(),D=p(np.exp(S[:,2])).tolist(),q=p(S[:,3]).tolist(),dep=np.median(dd,0).tolist(),next=nxt(S,61400,62136),past=nxt(S,58200,61400))
        if S0 is not None: r['blind']=[(c[0],*[float(x) for x in np.percentile(S0[:,0]+np.round((c[0]-np.median(S0[:,0]))/np.median(S0[:,1]))*S0[:,1],[2.3,15.9,50,84.1,97.7])]) for c in C]
        out[f'{i}_{j}']=r;np.save(f'smp/{i}_{j}.npy',S[::5]);json.dump(out,open('final.json' if not only else 'final_t.json','w'))
        print(i,j,src,'orb',orb,'TESS',len(C),'P %.4f(%.4f)'%(r['P'][1],(r['P'][2]-r['P'][0])/2),'len %.2f'%r['D'][1],'dep',np.round(r['dep'],2).tolist(),'next',[(x[3],round((x[4]-x[2])/2,3)) for x in r['next'][:2]],'BLIND',[(round(b[0],2),round(b[3],2),round((b[4]-b[2])/2,2)) for b in r.get('blind',[])],round(time.time()-t),'s',flush=True)
