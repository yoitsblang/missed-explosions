import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import json,csv,sys,numpy as np; from tau import tau; from search import run,LZ,best; from sv2 import T
G=json.load(open('trans_groups.json')); O=json.load(open('cand.json')); D=np.load('sp.npz'); dx={str(a):k for k,a in enumerate(D['I'])}; Q=np.load('sdssv/sv.npz') if os.path.exists('sdssv/sv.npz') else None; sx={str(a):k for k,a in enumerate(Q['I'])} if Q is not None else {}
rng=np.random.default_rng(48); W=.0015; same=lambda a,b,t=.004:abs(np.log((1+a)/(1+b)))<t
def judge(f,w,z,pipe):       # pipe = (z, class, warning) of the survey's own answer
    S,E,A,Le,La,sn=run(f.astype(float),w.astype(float)); b=best(S,E,A,Le,La); at=lambda x:np.hypot(max(S[np.abs(LZ-np.log1p(x))<=W].max(initial=0),0),max(E[np.abs(LZ-np.log1p(x))<=W].max(initial=0),0))
    hi=min(LZ[-1],np.log1p(1.2))-.01; p=1.
    if z<1.2: c=np.array([at(np.expm1(x)) for x in rng.uniform(LZ[0]+.01,hi,400)]); p=float((c>=at(z)).mean())
    q=pipe[1].startswith('QSO') and str(pipe[2])=='0' and same(pipe[0],z,.01)
    if b['typ']=='firm' and not same(b['z'],z): v='wrong'
    elif b['typ']=='limit' and b['z']>z+.012: v='wrong'
    elif (b['typ']=='firm' and same(b['z'],z)) or p<=.01 or q: v='right'
    else: v='open'
    return v,b['typ'],round(b['z'],4),round(p,3),'QSO' if q else ''
R={}
for g in('op','ctl'):
    for k in G[g]:
        i=k['i']; r={}
        if i in dx: r['desi']=judge(D['F'][dx[i]],D['V'][dx[i]],k['z'],(O[i]['desi'],O[i]['dt'],O[i]['warn']))
        if i in T and T[i]['sdss_id'] in sx: j=sx[T[i]['sdss_id']]; r['sv']=judge(Q['F'][j],Q['V'][j],k['z'],(float(T[i]['z_sdss']),T[i]['sdss_class'],0))
        v={x[0] for x in r.values()}; a='-' if not r else 'conflict' if {'right','wrong'}<=v else 'wrong' if 'wrong' in v else 'right' if 'right' in v else 'open'; R[i]=dict(g=g,z=k['z'],t=k['t'],c=k['c'],a=a,r=r)
        if g=='op' and r or a in('wrong','conflict'): print(g,i,k['z'],'tau %.1f'%k['t'],k['c'],a,r)
json.dump(R,open('transtest.json','w'))
from collections import Counter; from scipy.stats import fisher_exact
for g in('op','ctl'): print(g,Counter(x['a'] for x in R.values() if x['g']==g), 'bll+bcu',Counter(x['a'] for x in R.values() if x['g']==g and x['c']!='fsrq'))
n=lambda g,a:sum(x['g']==g and x['a']==a for x in R.values()); print('Fisher one-sided',fisher_exact([[n('op','wrong'),n('op','right')],[n('ctl','wrong'),n('ctl','right')]],alternative='greater'))
