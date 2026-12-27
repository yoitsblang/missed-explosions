import json,numpy as np
from math import exp
import fc3; from fc3 import *
if __name__=='__main__':
    D=[d for d in json.load(open('bt3d.json')) if d[7]<.24];rng=np.random.default_rng(3)
    for K in(1.,1.25,1.5):
        I=[];C=[];W=[];M=[];st=set()
        for T in np.arange(59600,61310,30):
            for o,r in R.items():
                f=fit(r,T)
                if f is None or f['nc']<6 or f['s']>.24 or (T-f['E'][-1][0])/exp(f['mu'])>=1: continue
                g=dict(f);g['s']=f['s']*K;_,d=sim(g,T,(14,30),1500,rng)
                if d[2]-T>90 or d[2]>=61340: continue
                n=r['nt'][(r['nt']>=T)&(r['nt']<d[2])]
                if len(n)<4 or max(np.diff(np.concatenate([[T],n,[d[2]]])))>9: continue
                S=[e[0] for e in r['E'] if e[0]>=T];x=S[0] if S else 1e9;P=exp(f['mu']);I.append(d[0]<=x<=d[2]);C.append(max(0,min(d[2],T+P)-max(d[0],T))/P);W.append(d[2]-d[0]);M.append(abs(x-d[1])/P);st.add(o)
        print(f'widen x{K}: n {len(I)} stars {len(st)} inside {np.mean(I):.3f} random phase {np.mean(C):.3f} width {np.mean(W):.1f} d, median miss {np.median(M):.3f} beats')
