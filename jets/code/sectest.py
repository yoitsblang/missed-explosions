# the light of the second telescope at my distance, at theirs, and at 400 random ones
import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import json,numpy as np; from search import run,LZ,best; from sv2 import T
O=json.load(open('cand.json')); Q=np.load('sdssv/sv.npz'); ix={str(a):k for k,a in enumerate(Q['I'])}; rng=np.random.default_rng(29); W=.0015; R={}
def at(S,E,z):
    i=np.abs(LZ-np.log1p(z))<=W; return float(S[i].max()),float(E[i].max())
def comb(s,e): return np.hypot(max(s,0),max(e,0))
for i,o in O.items():
    if i not in T or T[i]['sdss_id'] not in ix or not o['typ'] or o['typ']=='limit': continue
    k=ix[T[i]['sdss_id']]; S,E,A,Le,La,sn=run(Q['F'][k].astype(float),Q['V'][k].astype(float)); zt=float(T[i]['z_fit']); lo,hi=LZ[0]+.01,min(LZ[-1],np.log1p(1.2))-.01
    c=np.array([comb(*at(S,E,np.expm1(x))) for x in rng.uniform(lo,hi,400)]); f=o['z']; ff=np.expm1(np.log1p(f)+rng.choice([-1,1])*rng.uniform(.02,.1)); p=lambda z:float((c>=comb(*at(S,E,z))).mean())
    b=best(S,E,A,Le,La); R[i]=dict(mine=f,theirs=zt,flag=T[i]['z_flag'],known=o['known'],sm=at(S,E,f),st=at(S,E,zt),pm=p(f),pt=p(zt),pf=p(max(ff,.03)),snr=float(T[i]['snr']),b=(b['typ'],round(b['z'],4)))
json.dump(R,open('sectest.json','w')); same=lambda a,b:abs(np.log((1+a)/(1+b)))<.004
def show(t,g):
    X=[(i,r) for i,r in R.items() if g(r)]; print('##',t,len(X),'| seen at mine',sum(r['pm']<=.01 for _,r in X),'at theirs',sum(r['pt']<=.01 for _,r in X),'at false place',sum(r['pf']<=.01 for _,r in X))
    for i,r in X: print('  ',i,'mine %.4f p%.3f S%.1f E%.1f'%(r['mine'],r['pm'],*r['sm']),'| theirs %.4f p%.3f S%.1f E%.1f'%(r['theirs'],r['pt'],*r['st']),'flag',r['flag'],'listed',r['known'],'snr',round(r['snr'],1),'blind search',r['b'])
show('both agree',lambda r:same(r['mine'],r['theirs']))
show('mine = older listed, theirs not',lambda r:not same(r['mine'],r['theirs']) and r['known'] and same(r['mine'],r['known']))
show('only the two of us, or listed differs from both',lambda r:not same(r['mine'],r['theirs']) and not(r['known'] and same(r['mine'],r['known'])))
