# FROZEN RULE (see T1_rules.md). judge(L,T,skip): L = Gaia spectra of one event. No outside date, distance or type is used.
from cl2 import *
def judge(L,T,skip=None,noise=0,rng=None):
    if not L: return None
    Q=[s for s in L if lev(s[2])>0]
    if not Q: return None
    ok=[s for s in Q if np.nanmedian(s[2]/s[3])>=3] or Q; t=max(ok,key=lambda s:lev(s[2]))[0]
    n=[s for s in L if -40<=(s[0]-t)*365.25<=130]; h=gal([s for s in L if (s[0]-t)*365.25<-60 or (s[0]-t)*365.25>400])
    if h is not None and lev(h[0])>.7*max(lev(s[2]) for s in n): h=None; steady=True
    else: steady=False
    r=classify2(n,T,None,skip,noise,rng,h)
    if r: r['steady']=steady; r['ok']=bool(r['margin']>=.05 and r['gain']>=.05 and r['a']>=.3 and r['sn']>=5 and r['nsp']>=2 and not steady); r['tb']=round(t,3)
    return r
def report(O,n,key='true'):
    P=[r for r in O if r['ok']]; print(n,'| events',len(O),'| pass',len(P),end=' ')
    if P:
        k=sum(r['type']==r[key] for r in P); dz=np.array([abs(r['z']-r['zt']) for r in P if r['type']==r[key]]); print('| type right %d = %.0f%%'%(k,100*k/len(P)),'| z error median %.3f, 90%% within %.3f, >0.02: %d'%(np.median(dz),np.percentile(dz,90),(dz>.02).sum()),'|',dict(Counter(r[key]+'>'+r['type'] for r in P)))
    else: print()
if __name__=='__main__':
    dev=set(open('dev.txt').read().split()); C=known(dev); T=bank(C); rng=np.random.default_rng(5)
    for nz in(0,12,6,4):
        O=[]
        for c in C:
            r=judge(c['L'],T,c['id'],nz,rng)
            if r: r.update(true=c['type'],zt=c['z'],name=c['name']); O.append(r)
        report(O,f'dev, added noise {nz or "none"}'); [print('   wrong',r['name'],r['true'],r) for r in O if r['ok'] and r['type']!=r['true']]
    G=[(judge(L,T,i),sub) for i,_,z,L,sn,sub in galaxies()]; print('plain galaxies',len(G),'passing:',sum(bool(g[0] and g[0]['ok']) for g in G),'steady flag',sum(bool(g[0] and g[0]['steady']) for g in G))
