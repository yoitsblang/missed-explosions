# Sloan-V visits of the sure winds onto my grid, one connection -> ep5.npz ; get5.py
import json,time,numpy as np; from fv import get,urlv
S={s['i'] for s in json.load(open('sure.json'))}; o=[x for x in json.load(open('v3.json')) if x[0] in S and float(x[5])>3.5]; by={}
for x in o: by.setdefault(x[0],[]).append(x)
L=[]
for i,v in by.items():
    v.sort(key=lambda x:int(x[2])); 
    if len(v)>8: v=[v[int(round(k))] for k in np.linspace(0,len(v)-1,8)]
    L+=v
print('quasars',len(by),'visits',len(L),{i:len(v) for i,v in by.items()},flush=True); F=[];V=[];K=[];bad=[]
for n,x in enumerate(L):
    for tr in range(3):
        try: f,v=get(urlv(x[1],x[2],x[3],x[8])); F.append(f);V.append(v);K.append((x[0],int(x[1]),int(x[2]))); break
        except Exception as e: err=repr(e)[:80]; time.sleep(3+6*tr)
    else: bad.append((x[0],x[1],x[2],err)); print('bad',bad[-1],flush=True)
    if n%10==9: print(n+1,len(F),flush=True)
np.savez('ep5.npz',f=np.array(F),v=np.array(V),k=np.array(K,dtype='i8')); print('done',len(F),'bad',len(bad))
