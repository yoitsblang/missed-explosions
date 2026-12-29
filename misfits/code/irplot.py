import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import json,sys,numpy as np; sys.path.insert(0,'DATA/lens'); M='DATA/misfit/'; sys.path.insert(0,M); os.chdir('DATA/lens'); import zq
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
R=json.load(open(M+'rows.json'))+json.load(open(M+'rows2.json')); by={r['n']:r for r in R}
A=eval(sys.argv[2])
fig,ax=plt.subplots(3,2,figsize=(20,14))
for a,(n,z1,z2) in zip(ax.flat,A):
    x,f,e,r,b=zq.load('mf_'+by[n]['t']); k,s=zq.clean(x,f,e,r); x,f,e=x[k],f[k],e[k]*s; o=np.argsort(x); x,f,e=x[o],f[o],e[o]
    B=np.exp(np.linspace(np.log(.74),np.log(5.05),75)); i=np.digitize(x,B); X=[];F=[];E=[]
    for j in range(1,75):
        m=i==j
        if m.any(): w=1/e[m]**2; X.append((x[m]*w).sum()/w.sum()); F.append((f[m]*w).sum()/w.sum()); E.append(w.sum()**-.5)
    a.errorbar(X,F,E,fmt='o-',ms=4,lw=.8,c='#257de0'); a.set_xscale('log'); a.set_title(f"{n} G{by[n]['G']} red {z1} green {z2}"); a.set_ylim(0,np.nanpercentile(F,98)*1.3)
    for z,c in((z1,'#d62728'),(z2,'#1a9641')):
        for nm,l in(('Ha',.6565),('Hb',.4863),('MgII',.28),('CIII]',.1909),('HeI+Pg',1.087),('Pb',1.282),('Pa',1.876)):
            q=l*(1+z)
            if .74<q<5: a.axvline(q,c=c,lw=.8); a.text(q,a.get_ylim()[1]*(.97 if c=='#d62728' else .92),nm,color=c,fontsize=8)
plt.tight_layout(); plt.savefig(M+"pic/ir/"+sys.argv[1],dpi=60)
