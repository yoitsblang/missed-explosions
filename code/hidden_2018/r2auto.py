import json,math,os,numpy as np
P='F:/Clusters/nova/holes/'; Q=json.load(open(P+'r2_order.json')); U={u['oid']:u for u in json.load(open(P+'sel.json'))}; fx=lambda m:10**(-.4*(m-23.9)); O={}
for n,o in enumerate(Q):
    u=U[o]; f=P+f'sl/{o}.json'
    if not os.path.exists(f): print(n,o,'no light curve file',u['f']); O[o]=None; continue
    D=json.load(open(f)); near=[(round(math.hypot((q['ra']-u['ra'])*math.cos(math.radians(u['dec'])),q['dec']-u['dec'])*3600,2),z,q['f'],len(q['lc'])) for z,q in D.items()]; near.sort()
    if not near or near[0][0]>.9: print(n,o,'nearest curve',near[:3],u['f'].get('z'),u['f']['kind'])
    sl=[];re=[]
    for s,z,b,k in near:
        if s>1.2 or b=='zi': continue
        L=np.array(sorted(D[z]['lc'])); F=fx(L[:,1]); late=F[(L[:,0]>58950)]; 
        if len(late)<15: continue
        c=np.median(late); sc=1.48*np.median(abs(late-c)); e18=F[L[:,0]<58500]; e19=F[(L[:,0]>58500)&(L[:,0]<58850)]
        if len(e18)>5 and len(e19)>7: pk=np.percentile(e18,95)-c; sl.append((b[1],round((np.median(e19)-c)/pk,2),round((np.median(e19)-c)/(1.25*sc/len(e19)**.5),1)))
        T=L[L[:,0]>58750]; G=fx(T[:,1]); 
        for t in np.arange(58750,61400,30):
            m=(T[:,0]>=t)&(T[:,0]<t+30)
            if m.sum()>=5:
                d=np.median(G[m])-c; e=1.25*max(sc,1e-3)/m.sum()**.5
                if d>5*e and d>.12*c and d>.25*(np.percentile(e18,95)-c if len(e18)>5 else 0): re.append((b[1],int(t),round(d/c,2),int(m.sum())))
    O[o]=dict(slow=sl,re=re)
    if any(x[1]>.2 and x[2]>5 for x in sl) or len(re)>1: print(n,o,'SLOW' if any(x[1]>.2 and x[2]>5 for x in sl) else '',sl,'AGAIN' if len(re)>1 else '',re[:6])
json.dump(O,open(P+'r2_auto.json','w'),default=float)
