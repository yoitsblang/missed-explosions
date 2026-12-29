import json,numpy as np
K=json.load(open('key.json')); I=json.load(open('info.json')); ctl=set(str(t) for t in np.load('control_ids.npy'))
E={}
for l in open('eye_frozen_0555.txt'):
    n,z,s=l.split(); E[K[int(n)-1]]=(int(n),None if z=='?' else float(z),s)
same=lambda a,b:bool(abs(np.log((1+a)/(1+b)))<.02)
if __name__=='__main__':
    t=next(t for t in E if t not in ctl and I[t].get('sdss')) if any(I[t].get('sdss') for t in E if t in I) else None
    print(t,I.get(t)); print(sorted({k for t in I for k in I[t]})); print([t for t in ctl][:2],[t in I for t in list(ctl)[:3]])
