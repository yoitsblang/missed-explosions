import json,urllib.request,time,os
from concurrent.futures import ThreadPoolExecutor as TP
G=json.load(open('groups.json'));H={}
def q(ra,de):
    for k in range(4):
        try: r=urllib.request.urlopen(urllib.request.Request(f"https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=VII/294/catalog&-c={ra:.5f}{de:+.5f}&-c.rs=2.5&-out=Name,Type,z,Qpct".replace('+','%2B'),headers={'User-Agent':'research script'}),timeout=60).read().decode();break
        except Exception as e: r=None;time.sleep(5*(k+1))
    if r is None: return None
    L=[l for l in r.split('\n') if l and l[0]!='#'];j=[i for i,l in enumerate(L) if l.startswith('---')];return [l for l in L[j[0]+1:] if l.strip()] if j else []
t=q(187.27792,2.05239);assert t and '3C 273' in t[0],t
print('test',t,flush=True)
with TP(3) as p:
    for i,(g,r) in enumerate(zip(G,p.map(lambda g:q(g['ra'],g['de']),G))):
        if r is None: print('FAILED',g['o'],flush=True);continue
        H[g['o']]=r
        if r: print(g['o'],g['name'],g['ty'],g['n'],r,flush=True)
        if i%200==0: print(i,flush=True);json.dump(H,open('mq_raw.json','w'))
json.dump(H,open('mq_raw.json','w'));json.dump([a for a in H if H[a]],open('milliquas.json','w'));print('END',len(H),sum(map(bool,H.values())))
