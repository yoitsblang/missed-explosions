# per quarter of the camera: where does ZTF put a brightening of a quasar whose own light is 1.5-6 times brighter than the extra light? -> qmap.json, quarters.csv
import json,csv,sys,numpy as np
B=json.load(open('qbins.json')); C=json.load(open('abins.json')); B={str(q):B.get(str(q),[])+C.get(str(q),[]) for q in range(64)}; M={}; rng=np.random.default_rng(1)
def med(b,i):                                 # median over quasars of each quasar's median, with bootstrap error
    d={}; 
    for v in b: d.setdefault(v[7],[]).append(v[i])
    m=np.array([np.median(z) for z in d.values()]); w=np.array([min(len(z),15) for z in d.values()],float)
    def wm(m,w): o=np.argsort(m); c=np.cumsum(w[o]); return m[o][np.searchsorted(c,c[-1]/2)]
    bs=[wm(m[j],w[j]) for j in(rng.integers(0,len(m),len(m)) for _ in range(300))]; return float(wm(m,w)),float(np.std(bs)),len(m)
for ep,(t0,t1) in dict(before=(0,58779),after=(58781,99999)).items():
    for q in range(64):
        for s,l in((1,'up'),(-1,'down')):
            b=[v for v in B.get(str(q),[]) if t0<v[0]<t1 and v[5]==s and 1.5<=10**(.4*v[4])<6]
            if len({v[7] for v in b})<5: continue
            e,ee,n=med(b,2); m,me,_=med(b,3); M[f'{ep}{q}{l}']=dict(e=round(e,3),ee=round(ee,3),n=round(m,3),ne=round(me,3),quasars=n,alerts=len(b),farE=round(float(np.mean([abs(v[2])>.5 for v in b])),3),farN=round(float(np.mean([abs(v[3])>.5 for v in b])),3))
json.dump(M,open('qmap.json','w'))
if __name__=='__main__':
    f=csv.writer(open(sys.argv[1] if len(sys.argv)>1 else 'quarters.csv','w',newline='',encoding='utf8')); f.writerow('quarter_0_63 chip_ccdid quarter_qid when change quasars alerts pull_east_arcsec error pull_north_arcsec error_north share_over_half_arcsec_east_west share_over_half_arcsec_north_south'.split())
    for q in range(64):
        for ep in('before','after'):
            for l in('up','down'):
                m=M.get(f'{ep}{q}{l}'); 
                if m: f.writerow([q,q//4+1,q%4+1,'before 23 Oct 2019' if ep=='before' else 'after 23 Oct 2019','brighter' if l=='up' else 'fainter',m['quasars'],m['alerts'],m['e'],m['ee'],m['n'],m['ne'],m['farE'],m['farN']])
    a=[(M[f'after{q}up'],q) for q in range(64) if f'after{q}up' in M]
    for m,q in sorted(a,key=lambda x:-abs(x[0]['e'])): print(q,'chip',q//4+1,'q',q%4+1,m, 'down',M.get(f'after{q}down',{}).get('e'),'before',M.get(f'before{q}up',{}).get('e'))
