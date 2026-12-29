# rows of real SPHEREx light: rows for set A (sorted by published distance) and for the wrong ones (old order / new order). zrain.py calc | draw
import os,sys
for v in('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS'): os.environ[v]='1'
import json,glob,numpy as np; os.chdir('DATA/lens'); sys.path.insert(0,'.')
src=open('rainbow.py',encoding='utf8').read(); from zq import *
E=np.exp(np.linspace(np.log(.76),np.log(4.98),240)); C=(E[1:]*E[:-1])**.5
exec(src[src.index('def row('):src.index('for n,z,k in S:')])
if sys.argv[1]=='calc':
    from concurrent.futures import ThreadPoolExecutor
    out={}
    for f in('list.json','list2.json'):
        for j in json.load(open('../zaudit/'+f)):
            if not os.path.exists(f"spx/{j['id']}.json"): continue
            try: t=row(j['id'],0)
            except Exception as ex: continue
            if t: out[j['id']]=(t[0],t[1])
    np.savez('../zaudit/rows.npz',ids=list(out),A=np.array([v[0] for v in out.values()]),sn=np.array([v[1] for v in out.values()]),C=C); print(len(out))
