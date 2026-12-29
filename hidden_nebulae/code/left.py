import json,numpy as np
K=json.load(open('big/big.json')); k=np.array([[a,d,s] for _,a,d,s in K]); N=[x for x in json.load(open('hashlist.json')) if x[1]=='STEADY']
seen=json.load(open('hashseen.json')) if __import__('os').path.exists('hashseen.json') else {}
S=lambda a,d:60*np.degrees(np.arccos(np.clip(np.sin(np.radians(d))*np.sin(np.radians(k[:,1]))+np.cos(np.radians(d))*np.cos(np.radians(k[:,1]))*np.cos(np.radians(a-k[:,0])),-1,1)))
L=[]
for x in N:
    a,d=float(x[0][1:10]),float(x[0][10:]); s=S(a,d); i=[j for j in np.argsort(s) if s[j]<max(k[j,2]*1.15,3)][:3]; h=seen.get(x[6],'?'); L.append((x[0],x[6],round(x[2],1),x[3],x[4],x[5],[f'{K[j][0]} {s[j]:.0f}/{k[j,2]:.0f}' for j in i],h))
json.dump(L,open('left.json','w')); print(len(L),'in a big known cloud',sum(bool(l[6]) for l in L))
for l in L:
    if not l[6] and l[7] in('?','-'): print(l)
