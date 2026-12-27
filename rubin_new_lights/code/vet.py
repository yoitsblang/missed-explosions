# vet.py k.json l.json out.json : hard checks. Register (fresh), Gaia DR4 within 1.5", two separate moments, no movement, nothing negative, forced photometry, brightness
import sys,json,math,io,csv,statistics as S; from aup import aup as up; from fk import g; from reg import near,newest
from concurrent.futures import ThreadPoolExecutor as X
K=json.load(open(sys.argv[1])); L=json.load(open(sys.argv[2])); m=lambda f:31.4-2.5*math.log10(f) if f>0 else 99
x=up("select t.qid,g.source_id,distance(t.r0,t.d0,g.ra,g.dec)*3600 as s,g.phot_g_mean_mag as m,g.phot_variable_best_class as cl from tap_upload.pn t join gaiadr4.gaia_source g on distance(t.r0,t.d0,g.ra,g.dec)<0.00056",[(q['id'],q['ra'],q['dec']) for q in K])
if x[:3]=='ERR': sys.exit(x[:400])
G={}; [G.setdefault(r['qid'].strip(),[]).append((round(float(r['s']),2),r['m'] and round(float(r['m']),1),r['cl'])) for r in csv.DictReader(io.StringIO(x))]
def fp(q):
    try: return q['id'],[[round(x['r:midpointMjdTai'],4),x['r:band'],round(x['r:psfFlux'] or 0),round(x['r:psfFluxErr'] or 0)] for x in g('/api/v1/fp',{'diaObjectId':q['id'],'columns':'r:midpointMjdTai,r:band,r:psfFlux,r:psfFluxErr','output-format':'json'})]
    except Exception as e: return q['id'],str(e)[:100]
with X(3) as e: F=dict(e.map(fp,K))
out=[]
for n,q in enumerate(K,1):
    P=L[q['id']]; w=[]; T=sorted({round(x[1],2) for x in P}); r=near(q['ra'],q['dec'],3); gg=[v for v in G.get(q['id'],[]) if v[0]<1.5]
    a=S.mean(x[8] for x in P); d=S.mean(x[9] for x in P); mv=max(3.6e6*math.hypot((x[8]-a)*math.cos(math.radians(d)),x[9]-d) for x in P); hrs=(P[-1][1]-P[0][1])*24
    if r: w.append('REG '+r[0][1]+' '+r[0][4])
    if gg: w.append('gaia %s'%gg[0][:2].__str__())
    if hrs<.4: w.append('one moment')
    if mv>250: w.append('moves %d mas'%mv)
    if any(x[3]<0 for x in P): w.append('negative')
    if any(x[10] for x in P): w.append('dipole')
    if min(x[7] or 0 for x in P)<.7: w.append('rel %.2f'%min(x[7] or 0 for x in P))
    f=F[q['id']]
    if isinstance(f,str): w.append('fp? '+f)
    q.update(nr=n,why=w,fp=f,hrs=round(hrs,1),mvm=round(mv),reg=newest); out.append(q)
json.dump(out,open(sys.argv[3],'w')); ok=[q for q in out if not q['why']]; print(newest,len(out),'clean',len(ok))
for q in out: print(q['nr'],q['id'][-6:],q['ra'],q['dec'],'n',q['nl'],'nn',q['nn'],'h',q['hrs'],'mag',q['mag'],'tpl',q['tpl'],'r',q['ratio'],'lmc',round(math.hypot((q['ra']-80.9)*math.cos(math.radians(q['dec'])),q['dec']+69.75),0),q['why'])
