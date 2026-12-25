# light curves (SNAD service, one at a time) of the "stars" without a star -> sr/sl/<id>.json ; first table 2, then table 6 by amplitude.  sr/get.py <seconds>
import json,sys,time,os; sys.path.append('F:/Clusters/nova/holes'); import snad
P='F:/Clusters/nova/holes/sr/'; os.makedirs(P+'sl',exist_ok=True); snad.P=P; O=json.load(open(P+'pool.json')); X=json.load(open(P+'gx.json')); t0=time.time()
S=[o for o in O if o['id'] in X and not any(g[3]>=200 for g in X[o['id']])]; m=lambda o:min(x for x in(o['g'],o['r'],99) if x>0); S=[o for o in S if o['T']==2 or (m(o)<20.7 and max(o['ag'],o['ar'])>=.5)]
S.sort(key=lambda o:(o['T'],-(max(o['ag'],o['ar'])+(20.7-m(o))))); json.dump([o['id'] for o in S],open(P+'order.json','w')); BR=json.load(open(P+'brt_pool.json')); glare=lambda b:any(x[0]<10.5 or (x[0]<14.5 and abs(x[2])<4 and 8<abs(x[1])<30) for x in b); L=[o for o in S if not os.path.exists(P+f"sl/{o['id']}.json") and o['id'] in BR and not glare(BR[o['id']])]; print('pool',len(S),'to ask',len(L),flush=True); n=0
for o in L:
    if time.time()-t0>float(sys.argv[1]): print('time up'); break
    n+=snad.get(o['id'],o['ra'],o['dec']); time.sleep(.12)
    if n%50==0: print(n,round(time.time()-t0),'s',flush=True)
print('END',n)
