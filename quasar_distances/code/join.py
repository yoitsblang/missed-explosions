import json,numpy as np,collections; from scipy.spatial import cKDTree
M=json.load(open('mq.json'))['R']; Q=json.load(open('quaia.json'))['R']
xyz=lambda a,d:np.c_[np.cos(np.radians(d))*np.cos(np.radians(a)),np.cos(np.radians(d))*np.sin(np.radians(a)),np.sin(np.radians(d))]
M=[m for m in M if m[6]]; mx=xyz(np.array([float(m[0]) for m in M]),np.array([float(m[1]) for m in M])); qx=xyz(np.array([float(q[4]) for q in Q]),np.array([float(q[5]) for q in Q]))
d,i=cKDTree(qx).query(mx); ok=d<1.5/206265; print('milliquas with z',len(M),'quaia',len(Q),'matched',ok.sum())
J=[]
for m,o,k in zip(M,ok,i):
    if not o: continue
    q=Q[k]; z=float(m[6]); g=float(q[2]); J.append(dict(ra=float(q[4]),dec=float(q[5]),name=m[2],type=m[3],R=m[4],z=z,zs=m[6],rn=m[7],rz=m[8],zq=g,ez=float(q[3]),G=float(q[6]),bp=q[7],rp=q[8],w1=q[9],w2=q[10],dl=float(np.log((1+g)/(1+z)))))
json.dump(J,open('join.json','w')); D=np.array([abs(j['dl']) for j in J]); T=collections.Counter(j['type'][:1] for j in J); print(T)
S=[j for j in J if len(j['zs'].split('.')[-1])>=3]; print('three decimals',len(S),[ (t,sum(abs(j['dl'])>t for j in S)) for t in(.05,.1,.2,.3,.5)])
W=[j for j in S if abs(j['dl'])>.15 and abs(j['dl'])>4*j['ez']/(1+j['zq']) and j['type'][0] in 'QA']; print('strong clash',len(W)); print(collections.Counter(j['rz'] for j in W).most_common(25)); print(collections.Counter(j['rz'] for j in S).most_common(25))
for j in sorted(W,key=lambda j:j['G'])[:15]: print(j)
