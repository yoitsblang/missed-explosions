# public photometry of my undated supernovae from the Open Supernova Catalog (only used for date, speed, colour prior)
import json,os,urllib.request,urllib.parse,collections
from concurrent.futures import ThreadPoolExecutor as T
from prep import table,better
S=better(table()); P=json.load(open('pan.json'))
dated=lambda i:os.path.exists(f'ztf/{i}.json') and len(json.load(open(f'ztf/{i}.json')))>=5
I=[i for i,s in S.items() if .012<s['z']<.12 and not dated(i) and os.path.exists(f'gep/{i}.npy')]
print('undated',len(I),'of these in Pantheon+',sum(i in P for i in I))
def get(i):
    n=S[i]['name'].replace('AT ','').replace('SN ','').replace(' ',''); out=f'osc/{i}.json'
    if os.path.exists(out): return 'have'
    y=n[:4]; names=[('SN' if len(n)<=5 or n[4:].islower() else '')+n] if n[:2]=='20' else [n]
    for nm in dict.fromkeys(names+['SN'+n,'AT'+n,n]):
        for repo in ('sne-2015-2019','sne-2010-2014','sne-2020-2024'):
            try: b=urllib.request.urlopen(urllib.request.Request(f'https://raw.githubusercontent.com/astrocatalogs/{repo}/master/'+urllib.parse.quote(nm)+'.json',headers={'User-Agent':'research script'}),timeout=30).read()
            except urllib.error.HTTPError: continue
            except Exception as e: return 'err'
            d=list(json.loads(b).values())[0]; ph=[p for p in d.get('photometry',[]) if 'magnitude' in p and not p.get('upperlimit') and 'time' in p]
            json.dump(dict(name=nm,maxdate=d.get('maxdate'),ph=ph),open(out,'w')); return 'got'
    return 'none'
with T(10) as x: r=list(x.map(get,I))
print(collections.Counter(r)); n=collections.Counter(); B=collections.Counter()
for i in I:
    if not os.path.exists(f'osc/{i}.json'): continue
    d=json.load(open(f'osc/{i}.json')); k=[p for p in d['ph'] if 'gaia' not in json.dumps(p).lower()]; n['0-2' if len(k)<3 else '3-5' if len(k)<6 else '6-15' if len(k)<16 else '16+']+=1
    if len(k)>5: n['16+/6+ not in Pantheon+']+=i not in P; B.update({(p.get('band'),p.get('system'),p.get('instrument') or p.get('telescope')) for p in k})
print(n); print(B.most_common(40))
