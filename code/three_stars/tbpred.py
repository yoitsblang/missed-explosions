# coming passages from the random walk: python tbpred.py <tbm npz> <n>
from tb import *
z=np.load(sys.argv[1]);S=z['s'];c=z['c'];S=S[len(S)//3:];rng=np.random.default_rng(1);n=int(sys.argv[2]);print('samples',len(S),'cost median',np.median(c[len(c)//3:]).round(1),'best',z['cb'].round(1))
for k,nm in enumerate(NM): print('%s %.4f +- %.4f'%(nm,np.median(S[:,k]),S[:,k].std()),end=' | ')
i1=np.degrees(np.arccos(S[:,15]));i2=np.degrees(np.arccos(S[:,21]));I=np.degrees(np.arccos(np.clip(S[:,15]*S[:,21]+np.sin(np.radians(i1))*np.sin(np.radians(i2))*np.cos(S[:,16]),-1,1)));print('\nmutual tilt %.2f +- %.2f deg, e out %.3f +- %.3f'%(np.median(I),I.std(),np.median(np.hypot(S[:,19],S[:,20])),np.hypot(S[:,19],S[:,20]).std()))
T=np.arange(61395,62620,5/1440);W=S[rng.choice(len(S),n)];Q=[]
for v in np.vstack([z['best'][None],W]):
    p=path(v,T);F=np.array([v[6],v[7],1-v[6]-v[7]]);L=light(p,v[3:6],F);q=p.copy();sep=np.minimum(np.hypot(*(p[:,0,:2]-p[:,2,:2]).T)-v[3],np.hypot(*(p[:,1,:2]-p[:,2,:2]).T)-v[4])-v[5];near=sep<0;ev=[]
    d=np.diff(np.r_[0,near.astype(int),0]);a=np.where(d==1)[0];b=np.where(d==-1)[0]
    for x,y in zip(a,b):
        j=x+L[x:y].argmin();ev.append((T[j],1-L[j],(y-x)*5/60,T[x],T[y-1],p[j,2,2]<p[j,0,2]))
    Q.append(ev)
ref=Q[0]
for e in ref:
    m=[min(q,key=lambda r:abs(r[0]-e[0])) for q in Q[1:] if q];m=np.array([r[:5] for r in m if abs(r[0]-e[0])<1.5]);
    if len(m)<3: print('only in best',e);continue
    d=str(np.datetime64('1858-11-17')+np.timedelta64(int(round(np.median(m[:,0])*1440)),'m'));print('%s  MJD %.3f +- %.3f (68%%: %.3f to %.3f)  depth %.1f %% (%.1f-%.1f)  hours %.1f  in %d of %d  %s'%(d,np.median(m[:,0]),m[:,0].std(),*np.percentile(m[:,0],[16,84]),100*np.median(m[:,1]),*(100*np.percentile(m[:,1],[16,84])),np.median(m[:,2]),len(m),len(Q)-1,'bright star behind' if e[5] else 'bright star in front'))
