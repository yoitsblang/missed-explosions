import json,numpy as np
T=json.load(open('mgtest.json')); FAR=dict([('FeII2344',2344.21),('FeII2374',2374.46),('FeII2383',2382.76),('FeII2587',2586.65),('FeII2600',2600.17),('MgII2796',2796.35),('MgII2804',2803.53),('CIV1548',1548.2),('CIV1551',1550.77),('AlII1671',1670.79)]); N=dict([('Ca K',3934.8),('Ca H',3969.6),('G band',4305.6),('Mg b',5175.),('Na D',5894.6)])
def hits(F,zf,zt,tol=6): return [(n,m,round(l*(1+zt)-FAR[m]*(1+zf),1)) for n,l in N.items() for m in F if m in FAR and F[m][0]/F[m][1]>=4 and abs(l*(1+zt)-FAR[m]*(1+zf))<=(tol if n!='Mg b' else 10)]
H=[(n,zf,zt,hits(F,zf,zt)) for n,zf,zt,F,_ in T]; k=sum(bool(h[3]) for h in H); print('objects where the table redshift puts a galaxy line on a line of the far gas:',k,'of',len(H)); [print(*h) for h in H if h[3]]
rng=np.random.default_rng(3); Z=np.array([t[2] for t in T]); C=[]
for _ in range(5000):
    z=np.exp(np.log1p(Z)+rng.uniform(-.06,.06,len(Z)))-1; C.append(sum(bool(hits(T[i][3],T[i][1],max(z[i],.01))) for i in range(len(T))))
C=np.array(C); print('by chance (table redshift moved at random by up to 6 percent):',C.mean().round(1),'+-',C.std().round(1),'as many or more:',(C>=k).mean())
