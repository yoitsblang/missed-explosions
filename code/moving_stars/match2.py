# every register entry against every Gaia DR3 star that moves faster than 0.1"/yr, wound to the day of the entry -> ghosts.json
import pickle,math,json,glob,numpy as np,datetime as dt,collections,sys
T=pickle.load(open('../../unrep/two/tns.pkl','rb')); A=[]; I=[]
for f in ['pm500.csv','pm250.csv']+sorted(glob.glob('pp_*.csv')):
    for l in open(f):
        if l[0]=='s': continue
        p=l.rstrip('\n').split(','); I.append(int(p[0])); A.append([float(x) if x and x!='null' else np.nan for x in p[1:10]])
A=np.array(A); I=np.array(I); k=np.argsort(A[:,1]); A=A[k]; I=I[k]; PM=np.hypot(A[:,2],A[:,3])/1000; print('stars',len(A),'pm min %.3f'%PM.min(),flush=True); D=A[:,1]
Y=[]
for t in T:
    try: d=dt.date.fromisoformat(t[5][:10]); Y.append(d.year+(d.timetuple().tm_yday-1)/365.25)
    except Exception: Y.append(np.nan)
Y=np.array(Y)
def go(dx=0,dy=0,sign=1,R=2.,lo=.2):
    O=[]; w=60 if lo<1 else 260
    for n,t in enumerate(T):
        y=Y[n]
        if y!=y: continue
        d=t[0]+dy/3600; c=math.cos(math.radians(d)); a=t[1]+dx/3600/max(c,1e-3); p,q=np.searchsorted(D,[d-w/3600,d+w/3600])
        if p==q: continue
        X=((A[p:q,0]-a+540)%360-180)*c*3600; e=(y-2016)*sign; s=np.hypot(X+A[p:q,2]/1000*e,(D[p:q]-d)*3600+A[p:q,3]/1000*e); 
        for i in np.where((s<R)&(PM[p:q]>=lo))[0]: O.append((n,p+i,float(s[i])))
    return O
M=go(); F2=[m for m in go(lo=1.5) if m not in M]; M+=F2; bins=(.2,.3,.5,1,2,20); H=lambda M:[sum(a<=PM[j]<b for _,j,_ in M) for a,b in zip(bins,bins[1:])]
print('bins',bins); print('found',len(M),H(M),flush=True)
C=[go(dx,dy) for dx,dy in((90,0),(-90,0),(0,90),(0,-90))]; print('sky shift',[len(c) for c in C],np.mean([H(c) for c in C],0)); w=go(sign=-1); print('wrong way',len(w),H(w),flush=True)
def mags(j):
    G,b,r=A[j,5],A[j,6],A[j,7]; x=b-r
    if x!=x: return dict(G=G,x=None)
    x=min(max(x,-.4),4); X=min(x,2.9); r_=G+.12879-.24662*X+.027464*X*X+.049465*X**3; g_=G-.13518+.46245*min(x,2.4)+.25171*min(x,2.4)**2-.021349*min(x,2.4)**3+max(0,x-2.4)*.9; i_=G+.29676-.64728*X+.10141*X*X; return dict(G=G,x=round(x,2),g=round(g_,2),r=round(r_,2),i=round(i_,2))
O=[]
for n,j,s in M:
    t=T[n]; O.append(dict(tns=t[2],type=t[3],date=t[5][:10],mag=t[6],filt=t[7],grp=t[8],alias=t[9],ra=t[1],dec=t[0],gaia=str(I[j]),sra=A[j,0],sde=A[j,1],pmra=A[j,2],pmde=A[j,3],plx=round(A[j,4],2) if A[j,4]==A[j,4] else None,pm=round(float(PM[j]),3),sep=round(s,2),yr=round(float(Y[n]),2),**mags(j)))
json.dump(O,open('ghosts.json','w'),default=float); print(collections.Counter(o['filt'] for o in O).most_common()); print(collections.Counter(o['grp'] for o in O).most_common(20)); print(collections.Counter(o['type'] for o in O).most_common())
