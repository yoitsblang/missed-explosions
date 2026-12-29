# independent check: galaxy clusters known from ordinary pictures at the same spot
import json,io,contextlib,urllib.request,urllib.parse,math,time
from concurrent.futures import ThreadPoolExecutor as T
with contextlib.redirect_stdout(io.StringIO()): from gralcmp2 import M
S={}
for n,ra,de,zs,zl,lo,hi,g,k in M:
    if g>=1000 and hi-lo<=.1201 and zl<zs-.15 and zl>.03: S.setdefault((round(ra,3),round(de,3)),(n,ra,de,zs,zl,lo,hi,g))
S=list(S.values()); json.dump(S,open('spx/given.json','w')); print(len(S),'given values')
C=['J/ApJS/272/39','J/ApJS/253/56','J/ApJS/224/1','J/ApJ/807/178','J/MNRAS/500/1003','J/ApJS/265/55','J/A+A/685/A106']
def q(s):
    u='https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?'+urllib.parse.urlencode({'-source':','.join(C),'-c':'%f %+f'%(s[1],s[2]),'-c.rs':'90','-out.max':'8','-out.add':'_r','-out.all':''})
    for i in range(3):
        try: return s,urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research script'}),timeout=90).read().decode('utf8','replace')
        except Exception as e: x=repr(e); time.sleep(3)
    return s,x
with T(4) as p: R=list(p.map(q,S))
json.dump([[s,t] for s,t in R],open('spx/clus_raw.json','w'))
for s,t in R:
    print('##',s[0],'zl %.2f (%.2f-%.2f)'%s[4:7]); tab=None; hd=None
    for l in t.split('\n'):
        if l.startswith('#Name'): tab=l.split(':')[1].strip(); hd=None; continue
        if l.startswith('#') or not l.strip(): continue
        c=[x.strip() for x in l.split('\t')]
        if hd is None: hd=c; st=0; continue
        if st<2: st+=1; continue
        d=dict(zip(hd,c)); print('   ',tab,{k:d[k] for k in d if k in('_r','Name','ID','Cluster','CID','redMaPPer') or k.lower().startswith('z') or 'rich' in k.lower() or k in('lambda','RL','M500','N500','Rich')})
