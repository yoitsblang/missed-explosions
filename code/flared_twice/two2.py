# shape test: each burst one smooth hump, high above the limits around it -> two2.json
import json,os,numpy as np,collections
P='../../unrep/'; R=json.load(open('two1.json')); C=collections.Counter(); O={}
def iso(y,w,up=True):
    if not up: return iso(y[::-1],w[::-1])[::-1]
    B=[]
    for a,b in zip(y,w):
        B.append([a,b,1])
        while len(B)>1 and B[-2][0]>B[-1][0]: q=B.pop(); p=B.pop(); W=p[1]+q[1]; B.append([(p[0]*p[1]+q[0]*q[1])/W,W,p[2]+q[2]])
    return np.concatenate([[b[0]]*b[2] for b in B])
def uni(y,w):
    n=len(y); best=(1e99,None)
    for k in range(n+1):
        f=np.concatenate([iso(y[:k],w[:k]) if k else [],iso(y[k:],w[k:],False) if k<n else []]); c=float((w*(y-f)**2).sum())
        if c<best[0]: best=(c,f)
    return best
for o,r in R.items():
    F=next(P+k+'/'+o+'.json' for k in('dl','d') if os.path.exists(P+k+'/'+o+'.json')); d=json.load(open(F))
    D=[z for z in d['det'] if z.get('magpsf') and z['fid'] in(1,2) and z['isdiffpos'] in(1,'1','t')]; lim=[(z[0],z[1],z[2]) for z in d['non'] if z[2] and z[1] in(1,2)]
    ok=True; ch=[]
    for e in r['ep']:
        c=n=0; flat=0; pk=99; mx=0
        for f in(1,2):
            N=collections.defaultdict(list); [N[int(z['mjd'])].append((10**(-.4*(z['magpsf']-23.9)),max(z['sigmapsf'],.03))) for z in D if z['fid']==f and e['t0']-1<z['mjd']<e['t1']+1]
            if len(N)<2: continue
            t=sorted(N); y=np.array([np.mean([a for a,b in N[k]]) for k in t]); s=np.array([np.mean([a*b*.92 for a,b in N[k]])/len(N[k])**.5 for k in t])
            # limits just outside the burst count as zeros
            m=-2.5*np.log10(y.max())+23.9; pk=min(pk,m); mx=max(mx,(y/s).max())
            w=1/s**2; q=uni(y,w); c+=q[0]; n+=len(t)
        if not n: ok=False; break
        pre=sum(e['t0']-60<t<e['t0']-1 and l>pk+.3 for t,_,l in lim); post=sum(e['t1']+1<t<e['t1']+90 and l>pk+.3 for t,_,l in lim)
        ch.append(dict(chi=round(c/max(n-2,1),2),n=n,pk=round(pk,2),sn=round(float(mx),1),pre=pre,post=post,len=round(e['t1']-e['t0'])))
    if not ok: C['noband']+=1; continue
    a,b=r['ep']; T=[z['mjd'] for z in D]
    quiet=[sum(x<t<y for t,_,l in lim if l>19.8) for x,y in((0,a['t0']-60),(a['t1']+60,b['t0']-60),(b['t1']+60,1e9))]
    r['ch']=ch; r['quiet']=quiet; O[o]=r
json.dump(O,open('two2.json','w'),default=float); print(C,len(O))
def good(r,lo=0): 
    c=r['ch']; return all(q['chi']<2.5 and q['n']>=4 and q['pre']+q['post']>=2 and q['len']>=8 for q in c) and sum(q>=3 for q in r['quiet'])>=2 and r['quiet'][1]>=5
G=[o for o in O if good(O[o])]; print('good',len(G))
json.dump(G,open('two2sel.json','w'))
import itertools
for lim in(18.5,19,19.5,20,21): print(lim,sum(max(q['pk'] for q in O[o]['ch'])<lim for o in G))
print('sep',np.percentile([O[o]['sep'] for o in G],[10,50,90]) if G else '')
