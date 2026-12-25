# control for the subtraction test. 'known': catalogued events of the pool at their own date (a dot expected). 'empty': the candidates' galaxies one year after the flare (nothing expected)
import json,os,sys,time,random; sys.path.append('F:/Clusters/nova/holes'); import diff
from concurrent.futures import ThreadPoolExecutor as TP
P='F:/Clusters/nova/holes/'; O={o['id']:o for o in json.load(open(P+'sr/pool.json'))}; R=json.load(open(P+'sr/shape.json')); H=json.load(open(P+'sr/listed.json')); C=json.load(open(P+'sr/cand.json')); random.seed(5); t0=time.time()
K=[('K_'+i,i,0) for i in H if R[i]['k']=='single']; E=[('E_'+i,i,365) for i in C[:120]]; random.shuffle(K); random.shuffle(E); J=[x for p in zip(K[:40],E[:40]) for x in p]
def f(j):
    n,i,s=j
    if time.time()-t0>float(sys.argv[1]) or os.path.exists(P+f'df/{n}.json'): return
    r=R[i]
    try: x=diff.one(n,O[i]['ra'],O[i]['dec'],r['f'],r['field'],r['tp']+s)
    except Exception as e: x=repr(e)[:100]
    print(n,x if isinstance(x,str) else {k:x.get(k) for k in('k','sn','neg','fw','mag','core','err')},H.get(i,[''])[0][:60],round(time.time()-t0),flush=True)
with TP(1) as p: list(p.map(f,J))
print('END')
