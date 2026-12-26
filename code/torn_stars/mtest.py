# test of the search on flares whose nature is known from a spectrum (light curves of Anilkumar and others 2026, already free of dust)
import zipfile,io,sys,json,collections,numpy as np
D='lit/anil/'
def groups(t,f,e,fl):
    R={}
    for k,b in enumerate(('g.ztf','r.ztf')):
        m=(fl==b)&np.isfinite(f)&(e>0)&(e<60); N=collections.defaultdict(list); [N[int(x/20)].append((x,y,z)) for x,y,z in zip(t[m],f[m],e[m])]
        G=[(np.mean([q[0] for q in w]),np.average([q[1] for q in w],weights=[q[2]**-2. for q in w]),max(sum(q[2]**-2. for q in w)**-.5,.25*np.median([q[2] for q in w]))) for _,w in sorted(N.items()) if len(w)>=2]
        R['gr'[k]]=np.array(G).reshape(-1,3)
    return R
def feat(R):
    g,r=R['g'],R['r']
    if len(g)<8 or len(r)<8: return None
    ok=g[:,2]<max(8,.1*g[:,1].max()); g=g[ok]
    if len(g)<8: return None
    sm=[]   # a lone high group is no peak: mean of the group and its neighbours within 45 days
    for k in range(len(g)): q=g[max(0,k-1):k+2]; q=q[abs(q[:,0]-g[k,0])<45]; sm.append(np.average(q[:,1],weights=q[:,2]**-2.) if len(q)>1 else -9)
    i=int(np.argmax(sm)); pk=sm[i]; tp=g[i,0]
    if pk<=0: return None
    av=lambda v,a,b:(lambda q:(np.average(q[:,1],weights=q[:,2]**-2.),(q[:,2]**-2.).sum()**-.5,len(q)) if len(q) else None)(v[(v[:,0]>=tp+a)&(v[:,0]<tp+b)])
    pre=g[g[:,0]<tp-150]; P,Q=av(g,-25,25),av(r,-25,25); g2,r2=av(g,30,100),av(r,30,100); l=av(g,150,500)
    return dict(pk=pk,sn=pk/g[i,2],npre=len(pre),prms=(np.sqrt((pre[:,1]**2).mean())/pk if len(pre) else None),pmax=(np.sort(pre[:,1])[-2]/pk if len(pre)>1 else None),c1=(P[0]/Q[0] if P and Q and Q[0]>0 else None),c2=(g2[0]/r2[0] if g2 and r2 and r2[0]>0 else None),e2=(np.hypot(g2[1]/max(g2[0],.1),r2[1]/max(r2[0],.1)) if g2 and r2 else None),lr=(l[0]/pk if l else None),ls=(l[0]/l[1] if l else None))
def passes(x,strict=False):
    if x is None or x['sn']<8 or x['pk']<12: return 'too faint or too few data'
    if x['npre']<4: return 'no years before the flare'
    if x['prms']>.2 or x['pmax']>.4: return 'not quiet before'
    if x['c1'] is None or x['c2'] is None or x['lr'] is None: return 'gap after the peak'
    if x['c1']<.95 or x['c2']<.95: return 'not blue'
    if x['ls']<4 or x['lr']<.04: return 'no slow fade'
    return 'PASS'
def read(z,n):
    s=z.read(n).decode('utf8','replace').split('\n'); H=[l for l in s if l.startswith('#')]; B=[l for l in s if l and not l.startswith('#')]; h=B[0].split(','); c=[h.index(k) for k in h if k in('JD','flux','flux_unc','filter')] ; ix={k:next(i for i,q in enumerate(h) if q.strip().startswith(k)) for k in('JD',)}
    j=[i for i,q in enumerate(h) if q.strip().split(' ')[0]=='JD'][0]; f=[i for i,q in enumerate(h) if q.strip().split(' ')[0]=='flux'][0]; e=[i for i,q in enumerate(h) if q.strip().split(' ')[0]=='flux_unc'][0]; b=[i for i,q in enumerate(h) if q.strip().split(' ')[0]=='filter'][0]
    q=[l.split(',') for l in B[1:]]; fl=np.array([x[b].strip() for x in q]); g=lambda i:np.array([float(x[i] or 'nan') for x in q]); return H,g(j)-2400000.5,g(f),g(e),fl
if __name__=='__main__':
    for f in sys.argv[1:]:
        z=zipfile.ZipFile(D+f); C=collections.Counter(); O={}; cl=json.load(open('../anil.json')); K=collections.Counter()
        for n in z.namelist():
            if not n.endswith('.csv') or '__MACOSX' in n: continue
            o=n.split('/')[-1][:-4]
            try: H,t,y,e,fl=read(z,n); x=feat(groups(t,y,e,fl))
            except Exception as er: C['ERR '+repr(er)[:50]]+=1; continue
            p=passes(x); C[p]+=1; O[o]=(p,x)
            if p=='PASS': K[cl.get(o,{}).get('classification','?')]+=1
        print(f,sum(C.values()),dict(C.most_common())); print('   passed by class',dict(K.most_common(20))); json.dump(O,open('mtest_'+f[:3]+'.json','w'))
