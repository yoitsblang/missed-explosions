# extra light of a flare per half year from the full ZTF record: python extra.py ra dec quiet0 quiet1
import sys,numpy as np,datetime as D
from snad import cone
ra,de,q0,q1=map(float,sys.argv[1:5]); st=float(sys.argv[5]) if len(sys.argv)>5 else 120
j=cone(ra,de,1.5); day=lambda m:(D.date(1858,11,17)+D.timedelta(days=int(m))).isoformat()
for f in ('zg','zr','zi'):
    P=[]
    for o,v in j.items():
        if not isinstance(v,dict) or v['meta']['filter']!=f: continue
        p=np.array([(x['mjd'],x['mag'],x['magerr']) for x in v['lc'] if x.get('catflags',0)==0]); q=(p[:,0]>=q0)&(p[:,0]<=q1)
        if q.sum()<5: print(f,o,'no quiet base',len(p)); continue
        b=np.median(p[q,1]); F=10**(-.4*(p[:,1]-23.9)); P+=[(t,y-10**(-.4*(b-23.9)),b) for t,y in zip(p[:,0],F)]
    if not P: continue
    P=np.array(sorted(P)); n=np.floor(P[:,0]); N=np.array([(t,np.median(P[n==t,1])) for t in np.unique(n)]); print(f,'base %.2f'%np.median(P[:,2]))
    print('   ',' '.join('%s:%+.1f±%.1f(%d)'%(day(a)[:7],np.median(w),1.25*1.4826*np.median(abs(w-np.median(w)))/np.sqrt(len(w)),len(w)) for a in np.arange(58200,61010,st) for w in [N[(N[:,0]>=a)&(N[:,0]<a+st),1]] if len(w)>2))
