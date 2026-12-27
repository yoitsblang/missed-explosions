# second eclipse in ZTF for stars with one TESS eclipse. Rules: Sky Hunt/edge/E3_protocol.md
import json,sys,os,time,numpy as np
import fitx;from fitx import expo
CAP=20.
def trap(x,D,q=.4): h=D/2;return np.clip((h-np.abs(x))/(h*(1-q)),0,1)
def score(X,T,D,d,Ps):
    # best gain in chi-square over the trial periods; one depth for all filters within 30 %, between .5 and 1.6 d (magnitudes)
    t,y,s,fi=X[:,0]-T,X[:,1],X[:,2],X[:,3].astype(int);w=1/s**2;m=-2.5*np.log10(1-min(d,.95));c0=np.minimum(y*y*w,CAP);A=np.linspace(.5,1.6,12)*m;G=np.zeros(len(Ps));best=np.zeros(len(Ps))
    for k,P in enumerate(Ps):
        x=t-P*np.round(t/P);j=np.where(np.abs(x)<D/2)[0]
        j=j[np.abs(t[j])>D]        # the TESS eclipse itself is not counted again
        if not len(j): continue
        e=trap(x[j],D);r=y[j][None,:]-A[:,None]*e[None,:];c=np.minimum(r*r*w[j],CAP).sum(1)
        # each filter may differ by 30 %
        g=c0[j].sum()-c;a=g.argmax();G[k]=g[a];best[k]=A[a]
        if len(set(fi[j]))>1:
            tot=0
            for f in set(fi[j]):
                q=j[fi[j]==f];ee=trap(x[q],D);B=np.linspace(.7,1.3,7)*A[a];rr=y[q][None,:]-B[:,None]*ee[None,:];tot+=(c0[q].sum()-np.minimum(rr*rr*w[q],CAP).sum(1)-((np.linspace(.7,1.3,7)-1)/.3)**2).max()
            G[k]=max(G[k],tot)
    return G,best
def periods(P,sP,T,X,D):
    n=np.max(np.abs(X[:,0]-T))/P;st=D/8/max(n,1);w=3*max(sP,1e-5);k=int(np.ceil(w/st));k=min(k,6000);return P+np.linspace(-w,w,2*k+1)
def checks(X,T,P,D,d):
    m=-2.5*np.log10(1-min(d,.95));t=X[:,0]-T;x=t-P*np.round(t/P);sc=1.4826*np.median(np.abs(X[:,1]))+.003;use=np.abs(t)>D;inn=use&(np.abs(x)<D/2);low=use&(np.abs(x)<D/2+.02)&(X[:,1]>.5*m*np.maximum(trap(x,D),.6))&(X[:,1]>5*np.maximum(sc,X[:,2]*.9))
    fl=use&(np.abs(x)<D*.2);nor=fl&(X[:,1]<.3*m)&(3*X[:,2]<.5*m);return int(low.sum()),sorted(set(np.floor(X[low,0]).astype(int).tolist())),len(set(np.floor(X[nor,0]).tolist())),int(inn.sum()),len(set(np.floor(X[inn,0]).tolist()))
if __name__=='__main__':
    E=json.load(open('e3.json'));L=json.load(open('e3pick.json'));R=json.load(open('e3res.json')) if os.path.exists('e3res.json') and '-new' not in sys.argv else {};t0=time.time()
    for i in L:
        if i in R: continue
        p=E['P'][i];o=[a for a in E['O'][i] if a['period']];d=json.load(open(f'lce3/{i}.json')) if os.path.exists(f'lce3/{i}.json') else {}
        if not d or not o: R[i]=dict(g=p['g'],why='no light curve or no orbit');continue
        try: X=expo(d)
        except ValueError: R[i]=dict(g=p['g'],why='too few');continue
        nn=len(np.unique(np.floor(X[:,0])))
        if nn<100: R[i]=dict(g=p['g'],why='under 100 nights');continue
        # Gaia orbit whose period is the one used by them
        a=min(o,key=lambda a:abs(float(a['period'])-float(p['PG'])));P,sP=float(a['period']),float(a['period_error']);D=max(p['D'],.06);T=p['T'];Ps=periods(P,sP,T,X,D);G,b=score(X,T,D,p['d'],Ps);k=G.argmax();rng=np.random.default_rng(1);fr=np.linspace(2*D/P,1-2*D/P,40) if P>5*D else np.linspace(.3,.7,40);C=[];cc=[]
        for f in fr: g,_=score(X,T+f*P,D,p['d'],Ps);q=g.argmax();C.append(float(g[q]));cc.append(checks(X,T+f*P,Ps[q],D,p['d'])[:3])
        ok=lambda S,oth,c: bool(S>max(oth) and S>=25 and (len(c[1])>=1 or c[0]>=2) and c[2]<=1)
        c=checks(X,T,Ps[k],D,p['d']);fa=[ok(C[j],C[:j]+C[j+1:],cc[j]) for j in range(40)]
        near=np.abs(Ps-Ps[k])*np.max(np.abs(X[:,0]-T))/P<D/2;oth=G[~near];alt=float(Ps[~near][oth.argmax()]) if len(oth) and oth.max()>G[k]-9 else None
        R[i]=dict(g=p['g'],tic=p['tic'],P=P,sP=sP,D=D,d=p['d'],T=T,nP=len(Ps),S=float(G[k]),Pb=float(Ps[k]),dep=float(b[k]),Cmax=max(C),low=c[0],nights=c[1],normal=c[2],inside=c[3],nin=c[4],alt=alt,seen=ok(G[k],C,c),fa=sum(fa),nn=nn,note=p['note'],worst=float(G.max()));json.dump(R,open('e3res.json','w'))
        print(i,'TIC',p['tic'],'P %.3f(%.3f)'%(P,sP),'trials',len(Ps),'S %.0f control max %.0f'%(G[k],max(C)),'low',c[:3],'P new %.4f'%Ps[k],'other' if alt else '','SEEN' if R[i]['seen'] else '',flush=True)
    V=[r for r in R.values() if 'S' in r]
    for g in(1,2): U=[r for r in V if r['g']==g];print('group',g,len(U),'tested; seen again',sum(r['seen'] for r in U),'; false alarms expected',round(sum(r['fa'] for r in U)/40,2))
