# does the public scorer give exactly the outcomes of the back-test? alerts from our own copies; 40 stars fetched afresh and compared
import json,os,csv,sys,numpy as np,random
import score_b as S
os.makedirs('lc_t',exist_ok=True);R=list(csv.DictReader(open('past_61250.csv',encoding='utf8')))
for r in R:
    d=json.load(open(f"lc/{r['ztf']}.json"));json.dump(sorted([z[0],z[2]] for z in d['det'] if z[1] in(1,2) and z[4]==1 and z[3]==1),open(f"lc_t/{r['ztf']}.json",'w'))
random.seed(4);bad=0
for r in random.sample(R,40):
    a=S.alerts(r['ztf'],r['ra'],r['dec'],'lc_new');b=json.load(open(f"lc_t/{r['ztf']}.json"));a=[list(x) for x in a if x[0]<61401];b=[x for x in b if x[0]<61401]
    if a!=b: bad+=1;print('differs',r['ztf'],len(a),len(b),[x for x in a if x not in b][:3],[x for x in b if x not in a][:3])
print('fresh alerts: differ for',bad,'of 40',flush=True)
S.main('past_61250.csv','out_61250.csv','lc_t')
# compare with core.first / decided
from core import *
X=exposures();by=collections.defaultdict(list)
for k,f in enumerate(X[1]): by[f].append(k)
by={f:np.array(v) for f,v in by.items()};O={o['ztf']:o for o in csv.DictReader(open('out_61250.csv'))};n=e=0
for r in R:
    x=Star(r['ztf'],json.load(open(f"lc/{r['ztf']}.json")),X,by);v=x.view(61250);s=x.first(61250,v);o=O[r['ztf']]
    for w in(14,30):
        w1='' if not decided(v['deep'],61250,61250+w,MINOB[w]) else str(int(bool(s and s<61250+w)));n+=1
        if w1!=o[f'd{w}']: e+=1;print('OUTCOME differs',r['ztf'],w,repr(w1),repr(o[f'd{w}']),s,o['first']) if e<15 else 0
print('compared',n,'different',e)
