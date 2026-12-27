# alerts of active cores (ALeRCE class AGN) on the worst and the best quarters -> adet.json
import json,time,os
from concurrent.futures import ThreadPoolExecutor as TP
src=open('qdet.py').read(); ns={}; exec(src[:src.index('t=time.time()')].replace("'qdet.json'","'adet.json'"),ns); get,R=ns['get'],ns['R']
from quadof import quads
L=json.load(open('agn_list.json')); W={20,21,22,23,32,33,34,35,48,49,50,29}; G={0,7,2,4,43,52,59,27,36,19,56,15}; T=[]
for o,v in L.items():
    if o in R or v[2]<20: continue
    s=[q for f,q in quads(v[0],v[1])]
    if s and set(s)&W: T.append((0,o))
    elif s and set(s)<=G: T.append((1,o))
T.sort(key=lambda x:(x[0],hash(x[1]))); T=[o for _,o in T if _==0][:900]+[o for _,o in T if _==1][:300]; print(len(T),flush=True); t=time.time()
for i in range(0,len(T),40):
    if time.time()-t>3000: break
    with TP(2) as p:
        for o,d in p.map(get,T[i:i+40]): R[o]=d
    json.dump(R,open('adet.json','w')); print(len(R),round(time.time()-t),flush=True)
print('END',len(R))
