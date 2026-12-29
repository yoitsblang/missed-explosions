import json,urllib.request,time,sys,numpy as np; from concurrent.futures import ThreadPoolExecutor
L=[j for f in('list.json','list2.json','listr.json','listc.json') for j in json.load(open(f)) if j['set']!='A' and j['dec']>-24]
def one(j):
    d=.0008; c=d/np.cos(np.radians(j['dec'])); u=f"https://www.legacysurvey.org/viewer/desi-spec-dr1/1/cat.json?ralo={j['ra']-c:.5f}&rahi={j['ra']+c:.5f}&declo={j['dec']-d:.5f}&dechi={j['dec']+d:.5f}"
    for k in range(4):
        try: return j['id'],json.loads(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research script'}),timeout=40).read())
        except Exception as e: s=repr(e); time.sleep(3)
    return j['id'],{'err':s}
if len(sys.argv)>1: print(json.dumps(one(L[0]))[:500]); sys.exit()
with ThreadPoolExecutor(4) as ex: R=dict(ex.map(one,L))
json.dump(R,open('desi1.json','w')); print(len(L),'asked','errors',sum('err' in v for v in R.values()),'with spectrum',sum(bool(v.get('rd')) for v in R.values())); print(next((v for v in R.values() if v.get('rd')),None))
