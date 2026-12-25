# infrared rise after the explosion, all kept events (ir_neo.csv + ir_neo2.csv), same test for random epochs of the same galaxies as a false-alarm check -> ireb.json
import csv,json,numpy as np,collections,os
P='F:/Clusters/nova/sn/'; T={x['id']:x for x in json.load(open(P+'table.json'))}; v=json.load(open(P+'verdict.json')); D=collections.defaultdict(set)
for f in('ir_neo.csv','ir_neo2.csv'):
    for r in csv.DictReader(open(P+f)):
        if r['w1mpro'] and r['w2mpro'] and r['w1sigmpro'] and r['w2sigmpro'] and r['qual_frame']!='0': D[r['gid'][1:]].add((2000+(float(r['mjd'])-51544.5)/365.25,float(r['w1mpro']),float(r['w2mpro'])))
def test(G,t0):
    a=(G[:,0]>t0-.05)&(G[:,0]<t0+2); q=~a
    if a.sum()<3 or q.sum()<8: return None
    z=[]
    for k in(1,2):
        b=np.median(G[q,k]); s=1.48*np.median(abs(G[q,k]-b))+.012; d=np.sort(b-G[a,k])[::-1]; z.append((d[1]/s,d[0],b))   # second best season decides
    return z
O={}; F=[]
for i,L in D.items():
    if i not in v or not v[i]['keep']: continue
    L=np.array(sorted(L)); k=np.round((L[:,0]-2014.2)*2); G=np.array([(np.median(L[k==j,0]),np.median(L[k==j,1]),np.median(L[k==j,2])) for j in np.unique(k) if (k==j).sum()>4])
    if len(G)<11: continue
    t0=T[i]['V'][int(np.argmin([q[1] for q in T[i]['V']]))][0]; z=test(G,t0)
    if z: O[i]=dict(name=v[i]['name'],t0=t0,off=T[i]['gal'][0],z1=float(z[0][0]),z2=float(z[1][0]),d1=float(z[0][1]),d2=float(z[1][1]),W1=float(z[0][2]),W2=float(z[1][2]),G=G.tolist())
    for t in(2019.8,2021.6,2022.4): 
        z=test(G,t)
        if z: F.append((i,t,z[0][0],z[1][0]))
json.dump(O,open(P+'ireb.json','w')); print('tested',len(O))
for i,o in sorted(O.items(),key=lambda q:-min(q[1]['z1'],q[1]['z2']))[:12]: print(i,o['name'],'%.2f'%o['t0'],'off %.1f'%o['off'],'z1 %.1f z2 %.1f'%(o['z1'],o['z2']),'dW1 %.2f dW2 %.2f'%(o['d1'],o['d2']),'W1-W2 %.2f'%(o['W1']-o['W2']))
for c in(2.5,3,4): print('both >',c,'at the event:',sum(min(o['z1'],o['z2'])>c for o in O.values()),'of',len(O),' at false dates:',sum(min(f[2],f[3])>c for f in F),'of',len(F))
