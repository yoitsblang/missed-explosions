# reads the single measurement files (safe against garbled lines in dates.jsonl) -> hashlist.json
import json,glob,os; from judge import judge,verdict
from astropy.coordinates import SkyCoord; import astropy.units as u
have=set(); bad=0
for l in [x for q in ["dates.jsonl"]+glob.glob("dates_w*.jsonl")+glob.glob("dates_v1.jsonl") for x in open(q,encoding="utf8")]:
    try: have.add(json.loads(l)['name'])
    except Exception: bad+=1
import re; F=[f for f in glob.glob('ex/*.json') if re.match(r'J\d{3}\.',os.path.basename(f))]; L=[]; lost=[]
for f in F:
    n=os.path.basename(f)[:-5]
    if n not in have: lost.append(n)
    try: v,r,s=verdict(judge(json.load(open(f))['rows']))
    except Exception as e: print('unreadable',n,repr(e)[:80]); continue
    if v!='-': a=float(n[1:10]); L.append((v,s,r,n,a,float(n[10:])))
L.sort(key=lambda x:-x[1]); out=[]
for v,s,r,n,a,d in L: k=SkyCoord(a*u.deg,d*u.deg); out.append((n,v,s,r,round(k.galactic.l.deg,2),round(k.galactic.b.deg,2),k.to_string('hmsdms',sep=':',precision=1)))
json.dump(out,open('hashlist.json','w')); print('measured',len(F),'garbled lines',bad,'missing in dates.jsonl',lost,'steady or one date',len(out))
