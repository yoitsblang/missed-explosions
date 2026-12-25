# fair control: do known supernovae pass the same curve + both-channel rules, centre vs outside?
import sys,json,os,numpy as np; sys.path[:0]=['F:/Clusters','F:/Clusters/nova','F:/Clusters/nova/sn']; import vis,slope,judge,collections
C={c['id']:c for c in json.load(open('F:/Clusters/nova/sn/cand.json'))}; L=json.load(open('F:/Clusters/nova/sn/ctlcurve.json')); O=[]
for i in L:
    if not os.path.exists(f'F:/Clusters/pn/ep/{i}.csv'): continue
    c=C[i]; V=vis.visits(i); ce=c['gal'][0]<=2.5
    if len(V)<3: O.append((ce,'short',c['mn'],i,'')); continue
    k=int(V[:,1].argmin()); post=V[k:,1]; back=float(max(post[j]-post[j:].min() for j in range(len(post)))); fade=float(post[-1]-post[0]); ok=fade>=1.4 and back<.5 and (post<post.max()-.7).sum()>=2
    b=judge.cls(slope.sl(i)); pk=float(V[k,1]); keep=ok and (b=='yes' or (pk<19 and b!='no')); O.append((ce,'keep' if keep else 'curve fail' if not ok else 'both-channel fail',pk,i,b))
for ce,l in((True,'centre'),(False,'outside')):
    for lo,hi in((0,18),(18,19),(19,30)): q=[o for o in O if o[0]==ce and lo<=o[2]<hi]; print(l,'peak %g-%g'%(lo,hi),len(q),dict(collections.Counter(o[1] for o in q)))
    q=[o for o in O if o[0]==ce]; k=sum(o[1]=='keep' for o in q); print('  ALL',l,len(q),'keep',k,'%.0f%%'%(100*k/max(1,len(q))),dict(collections.Counter(o[4] for o in q)))
