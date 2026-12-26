# ZTF light curves (SNAD copy) and NEOWISE visits for the dust-glow hits -> ir/lc/<i>.json, ir/neo.json
import json,os,sys
sys.path.insert(0,'..'); os.makedirs('ir/lc',exist_ok=True)
from snad import cone
O=json.load(open('irvet.json'))
for i,o in enumerate(O):
    p='ir/lc/'+o['n'].split()[-1]+'.json'
    if os.path.exists(p): continue
    j=cone(o['ra'],o['de'],1.6)
    if 'err' in j: print('ERR',o['n']); continue
    json.dump(j,open(p,'w'))
print('lc done',flush=True)
src=open('../echo.py').read(); a=src.index('def visits'); b=src.index('for c in C:'); exec('import json,sys,os,math,numpy as np,time\nfrom gator import up\n'+src[a:b])
P='ir/neo.json'; N=json.load(open(P)) if os.path.exists(P) else {}
L=[(o['n'].split()[-1][:14],o['ra'],o['de']) for o in O if o['n'].split()[-1] not in N]; full={o['n'].split()[-1][:14]:o['n'].split()[-1] for o in O}
for k in range(0,len(L),35):
    c=L[k:k+35]; s=up(c); H=None; Q={x[0]:[] for x in c}
    for l in s.split('\n'):
        if l.startswith('|') and H is None: H=[h.strip() for h in l.split('|')[1:-1]]; W=[i for i,h in enumerate(l) if h=='|']; I={h:(W[j],W[j+1]) for j,h in enumerate(H)}
        if not l or l[0] in '|\\': continue
        g=lambda h:l[I[h][0]:I[h][1]].strip(); fl=lambda h:float('nan') if g(h) in('null','') else float(g(h))
        if g('qual_frame') in('0','null'): continue
        if g('name_01') in Q: Q[g('name_01')].append((fl('mjd'),fl('w1mpro'),fl('w1sigmpro'),fl('w2mpro'),fl('w2sigmpro')))
    if sum(bool(r) for r in Q.values())<len(c)/3: print('EMPTY',s[:200]); continue
    for q,r in Q.items(): N[full[q]]=visits(r) if r else []
    json.dump(N,open(P,'w')); print(k,len(c),sum(bool(r) for r in Q.values()),flush=True)
print('END')
