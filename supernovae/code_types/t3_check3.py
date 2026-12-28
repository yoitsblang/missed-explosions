# second check of T3: nearest NED galaxy (type G) within 30 arcsec, spectroscopic redshifts only, 10,000 shuffles. Resumable
import sys,json,time,os,random,urllib.request,urllib.parse,statistics as st; import importlib.util as iu; _s=iu.spec_from_file_location('nedt','F:/Clusters/nova/pn/ned.py'); _m=iu.module_from_spec(_s); _s.loader.exec_module(_m); ned=_m.ned; from concurrent.futures import ThreadPoolExecutor
B='F:/Clusters/nova/cls/big/'; P=[o for o in json.load(open(B+'run3.json')) if o['ok']]; F=B+'ned3.json'; H=json.load(open(F)) if os.path.exists(F) else {}; T0=time.time(); G0={a['id']:a['gal'] for a in json.load(open(B+'at.json',encoding='utf8'))}   # run3.json's own 'gal' is the share of galaxy light, not the distance
def look(g):
    u='https://ned.ipac.caltech.edu/srs/ObjectLookup?'+urllib.parse.urlencode({'json':json.dumps({'name':{'v':g}})}); r=json.loads(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research script'}),timeout=60).read()).get('Preferred',{}).get('Redshift',{}) or {}; return {k:r.get(k) for k in('Value','Uncertainty','RefCode','QualityFlag')}
def one(o):
    if o['name'] in H or time.time()-T0>540: return
    for k in range(3):
        try:
            L=[x for x in ned(float(o['ra']),float(o['dec']),.5) if x['prefphytype']=='G']; h=dict(near=round(L[0]['sep'],2),galaxy=L[0]['prefname'],red=look(L[0]['prefname'])) if L else dict(near=None); H[o['name']]=h; return
        except Exception as e: er=repr(e)[:80]; time.sleep(3)
    print(o['name'],er,flush=True)
with ThreadPoolExecutor(4) as p: list(p.map(one,P))
json.dump(H,open(F,'w')); print(len(H),'of',len(P),'%.0f s'%(time.time()-T0))
if len(H)==len(P):
    core=lambda o:(H[o['name']]['near'] is not None and H[o['name']]['near']<=1.5) or (G0[o['id']] and G0[o['id']][0]<=1.5)
    S=[(o['name'],o['type'],o['z'],H[o['name']]['red']['Value'],bool(core(o)),H[o['name']]['near']) for o in P if H[o['name']]['near'] is not None and str(H[o['name']]['red'].get('QualityFlag') or '').startswith('S') and H[o['name']]['red'].get('Value') is not None]
    def score(z,h): return sum(abs(a-b)<=.02 for a,b in zip(z,h))
    for lab,K in(('all',S),('not in a core',[s for s in S if not s[4]])):
        z=[s[2] for s in K]; h=[s[3] for s in K]; k=score(z,h); random.seed(1); b=h[:]; best=0; good=0
        for _ in range(10000): random.shuffle(b); q=score(z,b); best=max(best,q); good+=q>=k
        print(lab,': with a spectroscopic galaxy',len(K),'within 0.02:',k,'= %.1f%%'%(100*k/max(len(K),1)),'median error %.4f'%st.median(abs(a-c) for a,c in zip(z,h)),'| shuffles as good',good,'of 10000, best shuffle',best)
    print('misfits',[s for s in S if abs(s[2]-s[3])>.02]); print('answers in a core',sum(bool(core(o)) for o in P),'of',len(P)); json.dump(S,open(B+'check3.json','w'))
