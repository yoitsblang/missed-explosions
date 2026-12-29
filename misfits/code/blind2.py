# the ones DESI calls STAR: shuffled, numbered 501.., with the same three-method candidates; key2.json kept apart
import blind,json,numpy as np,match,os
G=json.load(open('groups.json')); k=[x for x in G if 'star' in x.lower()][0]; ids=sorted(G[k]); np.random.default_rng(29).shuffle(ids); json.dump(ids,open('key2.json','w')); it=[]
for n,t in enumerate(ids):
    try: C=blind.cands(t,match.corr(match.shape(t),[x for x in blind.T if x[0]!=t[-7:]]))
    except KeyError as e: C=[]
    it.append((n+501,t,C))
for s in range(0,len(it),28): blind.sheet(it[s:s+28],f'sh/s{s//28+1:02d}.png',W=780,H=150)
print(k,len(it),-(-len(it)//28))
