# table for users: quarter, how many times the core outshines the extra light -> where the alert is placed (middle, 5%, 95%)
import json,csv,sys,numpy as np
B=json.load(open('qbins.json')); C=json.load(open('abins.json')); W=csv.writer(open(sys.argv[1]+'/pull_table.csv','w',newline='',encoding='utf8')); W.writerow('rcid core_over_extra_from core_over_extra_to cores alerts east_middle east_5pct east_95pct north_middle north_5pct north_95pct'.split())
for q in range(64):
    b=[v for v in B.get(str(q),[])+C.get(str(q),[]) if v[0]>58818 and v[5]>0]
    for a,c in((.5,1.5),(1.5,3),(3,6),(6,15)):
        z=[v for v in b if a<=10**(.4*v[4])<c]; n={}
        for v in z: n.setdefault(v[7],[]).append(v)
        if len(n)<5: continue
        w=np.concatenate([[1/len(k)**.5]*len(k) for k in n.values()]); X=np.array([v[2] for k in n.values() for v in k]); Y=np.array([v[3] for k in n.values() for v in k])
        def p(x,f): o=np.argsort(x); s=np.cumsum(w[o]); return round(float(x[o][np.searchsorted(s,f*s[-1])]),2)
        W.writerow([q,a,c,len(n),len(z)]+[p(X,f) for f in(.5,.05,.95)]+[p(Y,f) for f in(.5,.05,.95)])
