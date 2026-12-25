# does BP+RP lose the same light as G?  slope of (BP+RP) flux against G flux over all transits; a real point event gives the colour-expected 1.1-1.7
import sys,json,os,numpy as np; sys.path[:0]=['F:/Clusters','F:/Clusters/nova','F:/Clusters/nova/sn']; import ep
def sl(i):
    D={}
    for k in('g','bp','rp'):
        try: L=ep.lc(i,k)
        except Exception: return None
        if np.ndim(L)<2 or len(L)<3: return None
        D[k]=L[np.isfinite(L[:,1])]
    P=[]
    for r in D['g']:
        a=[D[k][np.abs(D[k][:,0]-r[0]).argmin()] for k in('bp','rp')]
        if all(abs(q[0]-r[0])<.01 for q in a): P.append((r[1],a[0][1]+a[1][1]))
    P=np.array(P)
    if len(P)<4: return None
    x,y=P[:,0],P[:,1]
    # weights: BP+RP scatter grows with the host; robust line (Theil-Sen) with bootstrap error
    def ts(x,y):
        a,b=np.triu_indices(len(x),1); d=x[b]-x[a]; g=np.abs(d)>.15*np.ptp(x); 
        if g.sum()<2: return np.nan
        s=(y[b]-y[a])[g]/d[g]; w=np.abs(d[g]); o=np.argsort(s); c=np.cumsum(w[o]); return s[o][np.searchsorted(c,c[-1]/2)]
    s=ts(x,y); R=np.random.default_rng(1); B=[ts(x[j],y[j]) for j in (R.integers(0,len(x),len(x)) for _ in range(120))]; e=np.nanpercentile(B,[16,84]); return float(s),float((e[1]-e[0])/2),len(P)
if __name__=='__main__':
    T=json.load(open('F:/Clusters/nova/sn/table.json')); R=set(json.load(open('F:/Clusters/nova/sn/reversed.json'))); nm=json.load(open('F:/Clusters/nova/sn/names.json')); C=[i for i in json.load(open('F:/Clusters/nova/sn/ctlcurve.json')) if os.path.exists(f'F:/Clusters/pn/ep/{i}.csv')]
    O={x['id']:sl(x['id']) for x in T if x.get('V')}; K={i:sl(i) for i in C}; json.dump(dict(ours=O,known=K),open('F:/Clusters/nova/sn/slope.json','w'))
    def q(l,v): v=[a for a in v if a and np.isfinite(a[0])]; s=np.array([a[0] for a in v]); e=np.array([a[1] for a in v]); print('%-30s n%3d'%(l,len(v)),'slope 10/25/50/75/90%%: %s'%np.percentile(s,[10,25,50,75,90]).round(2),'err med %.2f'%np.nanmedian(e),'in 0.8-2.2: %d'%((s>.8)&(s<2.2)).sum()) if len(v)>2 else print(l,v)
    q('known supernovae',K.values()); X={x['id']:x for x in T if x.get('V')}; pk=lambda i:min(v[1] for v in X[i]['V'])
    q('published S',[O[i] for i in O if i in nm])
    for l,f in(('centre',lambda i:X[i]['gal'][0]<=2.5),('outside',lambda i:X[i]['gal'][0]>2.5)):
        for lo,hi in((0,18.5),(18.5,19.2),(19.2,30)):
            for s in('pass','fail'): q(f'{l} {s} {lo}-{hi}',[O[i] for i in O if f(i) and X[i]['st']==s and lo<=pk(i)<hi])
    q('backwards only',[O[i] for i in O if i in R and X[i]['st']!='pass'])
