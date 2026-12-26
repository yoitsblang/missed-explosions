import json,math,os,numpy as np
P='F:/Clusters/nova/holes/'; U={u['oid']:u for u in json.load(open(P+'sel.json'))}; H=json.load(open(P+'hnames.json')); H={v:k for k,v in H.items()} if str(list(H.keys())[0]).startswith('H') else H; O=[]
for o,u in U.items():
    f=P+f'sl/{o}.json'
    if not os.path.exists(f): continue
    best=None
    for z,q in json.load(open(f)).items():
        if math.hypot((q['ra']-u['ra'])*math.cos(math.radians(u['dec'])),q['dec']-u['dec'])*3600>1.2 or len(q['lc'])<40: continue
        L=np.array(sorted(q['lc'])); F=3631e6*10**(-.4*L[:,1]); t=(L[:,0]-58119)/365.25; late=t>3
        if late.sum()<15: continue
        b=np.median(F[late]); s=1.48*np.median(abs(F[late]-b)); k=np.round(L[:,0]/20); T=[(t[k==j].mean(),np.median(F[k==j])-b,1.25*s/(k==j).sum()**.5) for j in np.unique(k) if (k==j).sum()>=3 and t[k==j].mean()<3]
        if len(T)<4: continue
        T=np.array(T); i=int(T[:,1].argmax()); A=T[i,1]
        if A/T[i,2]<6: continue
        hi=T[(T[:,1]>.4*A)&(T[:,1]>3*T[:,2])]; d=(hi[-1,0]-T[0,0])*365; r=(q['f'],round(A),round(A/T[i,2],1),round(T[0,0]+2018,2),round(T[i,0]+2018,2),round(hi[-1,0]+2018,2),round(d),len(hi))
        if best is None or r[2]>best[2]: best=r
    if best: O.append((best[6],o,H.get(o),u['ra'],u['dec'],best))
O.sort(reverse=True); print(len(O)); [print(x) for x in O[:45]]
