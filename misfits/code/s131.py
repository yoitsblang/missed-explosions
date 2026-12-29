import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import json,sys,numpy as np; sys.path.insert(0,'DATA/lens'); os.chdir('DATA/lens'); import zq
t=json.load(open('DATA/misfit/key.json'))[130]; d=json.load(open(f'spx/mf_{t}.json')); print(type(d), list(d)[:6] if isinstance(d,dict) else (len(d),d[0]))
x,f,e,r,b=zq.load('mf_'+t); k,s=zq.clean(x,f,e,r); o=np.argsort(x)
for lo,hi in ((1.05,1.22),(1.85,2.15),(2.4,2.95)):
    print('---',lo,hi)
    for i in o:
        if lo<x[i]<hi: print(round(float(x[i]),4),round(float(f[i]),1),'+-',round(float(e[i]),1),'kept' if k[i] else 'dropped', 'rest',round(float(x[i]/4.09),4))
