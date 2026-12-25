# slow "variable stars" of the ZTF star catalogue (Chen et al. 2020) away from the Milky Way -> sr/pool.json ; how many are catalogued supernovae?
import zipfile,json,math,sys,collections; sys.path.append('F:/Clusters/nova/holes'); import numpy as np,known,other
P='F:/Clusters/nova/holes/sr/'; D=math.pi/180; sb=math.sin(27.12825*D); cb=math.cos(27.12825*D)
b=lambda a,d:math.asin(math.sin(d*D)*sb+math.cos(d*D)*cb*math.cos((a-192.85948)*D))/D
O=[]; n=[0,0]; ty=collections.Counter()
fl=lambda s:float(s) if s.strip() else 0.
for T,f in((2,'Table2.txt'),(6,'Table6.txt')):
    with zipfile.ZipFile(P+f'dl/{f}.zip').open(f) as h:
        for L in h:
            if not L.startswith(b'ZTFJ'): continue
            L=L.decode(); q=L.split(); n[T==6]+=1
            if T==2: a,d=float(q[2]),float(q[3]); 
            else: a,d=float(q[1]),float(q[2])
            B=b(a,d)
            if abs(B)<10: continue
            if T==2:
                t=L[203:212].strip()
                if t not in('SR','Mira') and fl(L[50:62])<60: continue
                ty[t]+=1; O.append(dict(id=q[0],ra=a,dec=d,b=round(B,1),T=2,type=t,per=fl(L[50:62]),g=fl(L[89:95]),r=fl(L[96:102]),ag=fl(L[175:180]),ar=fl(L[181:186]),ng=int(fl(L[130:133])),nr=int(fl(L[134:138]))))
            else:
                pg,pr,ag,ar,ng,nr,fg,fr=map(float,q[5:13]); 
                if not((pg>60 and ag>=.2 and fg<-3) or (pr>60 and ar>=.2 and fr<-3)): continue
                O.append(dict(id=q[0],ra=a,dec=d,b=round(B,1),T=6,type='susp',per=max(pg,pr),g=float(q[3]),r=float(q[4]),ag=ag,ar=ar,ng=int(ng),nr=int(nr)))
print('rows',n,'pool',len(O),ty,collections.Counter(o['T'] for o in O)); L=[(o['id'],o['ra'],o['dec']) for o in O]; K=known.best(L,3); Q=other.near(L,3)
for o in O: o['K']=[list(map(str,x)) for x in K.get(o['id'],[])][:2]; o['Q']=[list(map(str,x)) for x in Q.get(o['id'],[])][:2]
json.dump(O,open(P+'pool.json','w')); w=lambda o:any('2018-01'<=x[4][:7]<='2019-07' for x in o['K'])
for T in(2,6):
    S=[o for o in O if o['T']==T]; print('table',T,len(S),'catalogued, right date',sum(map(w,S)),'other date',sum(bool(o['K']) and not w(o) for o in S),'types',collections.Counter(x[3] for o in S if w(o) for x in o['K'][:1]).most_common(8)); print('  amplitude g of the right-date ones',np.percentile([o['ag'] for o in S if w(o)] or [0],[5,25,50,75,95]),'period',np.percentile([o['per'] for o in S if w(o)] or [0],[5,25,50,75,95]))
