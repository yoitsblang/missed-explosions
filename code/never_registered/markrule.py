# the ones the sorting rule threw out get their verdict: markrule.py N  (wantN, keepN, ampN)
import json,sys
P='F:/Clusters/nova/unrep/'; n=sys.argv[1]; E=json.load(open(P+'eye.json')); json.dump(E,open(P+f'eye_before_rule{n}.json','w')); W=json.load(open(P+f'want{n}.json')); K=set(json.load(open(P+f'keep{n}.json'))); A=json.load(open(P+f'amp{n}.json')); c=[0,0]
for o in W:
    if o in K or o in E: continue
    k=0<A[o][0]<1.5; E[o]='weak' if k else 'galaxy core that keeps flickering'; c[k]+=1
json.dump(E,open(P+'eye.json','w'),indent=0); print('core,weak',c)
