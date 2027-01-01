import numpy as np,glob,collections as C
from scipy.spatial import cKDTree
exec(open('count.py').read().split("print('P',P.sum())")[0])
def xyz(r,d):r,d=np.radians(r),np.radians(d);return np.c_[np.cos(d)*np.cos(r),np.cos(d)*np.sin(r),np.sin(d)]
Q=np.concatenate([np.fromstring(open(f).read().split('\n',1)[1].replace('\n',',').strip(','),sep=',').reshape(-1,5) for f in glob.glob('raw/quaia_*.tsv')])
d,i=cKDTree(xyz(Q[:,0],Q[:,1])).query(xyz(M['ra'],M['de']));ok=d<np.radians(1/3600);zq=np.where(ok,Q[i,2],np.nan);eq=np.where(ok,Q[i,3],np.nan);np.savez('gaia.npz',zq=zq,eq=eq,g=np.where(ok,Q[i,4],np.nan))
print('Quaia rows',len(Q),'matched to Milliquas',ok.sum())
t=np.load('two.npz');h=np.load('three.npz');best=t['best'];n=len(z)
def vote(a,b,k,lab):   # a old, b new; counts only if the two are far enough apart to tell
    k=k&np.isfinite(zq)&np.isfinite(a)&np.isfinite(b);ea,eb=np.abs(zq-a)/(1+zq),np.abs(zq-b)/(1+zq)
    N=k&(eb<.05)&(ea>.1);O=k&(ea<.05)&(eb>.1);print(f'{lab:42s} with Gaia value {k.sum():6d}  clear {N.sum()+O.sum():6d}  for new {N.sum():6d}  for old {O.sum():6d}');return N,O
N,O=vote(z,best,h['new'],'settled by two surveys (new rows)')
for j in np.where(O)[0]:print('   against us:',M['name'][j],M['rmag'][j],M['ref'][j],'old',z[j],'new %.4f gaia %.3f +- %.3f'%(best[j],zq[j],eq[j]))
vote(z,best,t['t']&h['old'],'settled, already sent')
# control: agreed rows, a wrong value borrowed from another quasar
g=np.random.default_rng(3);cl=P&(np.abs(A['DQ_z']-z)/(1+z)<.003)&(np.abs(A['Q16_z']-z)/(1+z)<.003);w=np.where(cl)[0];w=g.choice(w,20000,False);f=np.full(n,np.nan);f[w]=z[g.permutation(w)];c=np.zeros(n,bool);c[w]=True
vote(f,z,c,'control: right value is "new"')
# one survey against, none for
one=h['one']&~h['old'];dq=np.load('raw/desi_qsocat.npz');zw=np.where(A['DQ_i']>=0,dq['ZWARN'][np.maximum(A['DQ_i'],0)],-1)
S=np.where(np.isfinite(A['Q16_z']),A['Q16_z'],A['SPQ_z']);D=np.where(zw==0,A['DQ_z'],np.nan);V=A['VQ_z']
res={}
for lab,X in(('SDSS',S),('DESI',D),('SDSS-V',V)):
    vote(z,X,one,'one survey against: '+lab)
    for r,_ in C.Counter(M['ref'][one&np.isfinite(X)]).most_common(5):res[lab,r]=vote(z,X,one&(M['ref']==r),'      cited '+r)
