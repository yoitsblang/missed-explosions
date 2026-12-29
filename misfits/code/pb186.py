import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import json,sys,numpy as np; sys.path.insert(0,'DATA/lens'); K=json.load(open('key.json')); os.chdir('DATA/lens'); import zq
from scipy.optimize import curve_fit
t=K[185]; x,f,e,r,b=zq.load('mf_'+t); k,s=zq.clean(x,f,e,r); print(len(x),k.sum(),s); x,f,e=x[k],f[k],e[k]*s; o=np.argsort(x); x,f,e=x[o],f[o],e[o]
i=(x>3.85)&(x<5.0); g=lambda x,a,m,w,b0,b1:b0+b1*(x-4.5)+a*np.exp(-.5*((x-m)/w)**2)
for m0 in (4.63,4.3,4.1,4.85):
    try: p,c=curve_fit(g,x[i],f[i],p0=[800,m0,.045,2200,300],sigma=e[i],absolute_sigma=True,bounds=([-3000,m0-.08,.03,0,-9e3],[9000,m0+.08,.09,9e3,9e3])); q=((f[i]-g(x[i],*p))/e[i])**2; sc=max(1,q.sum()/(i.sum()-5)); print(m0,'fit',np.round(p,3),'sigma',round(p[0]/(c[0,0]*sc)**.5,1),'z Pb',round(p[1]/1.2822-1,3),'+-',round((c[1,1]*sc)**.5/1.2822,3),'chi',round(sc,2))
    except Exception as x_: print(m0,x_)
print([(round(float(a),3),round(float(b)),round(float(c))) for a,b,c in zip(x,f,e) if a<3.85 and a>1.0])
