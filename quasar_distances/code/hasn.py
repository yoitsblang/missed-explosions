# how clearly is hydrogen (H-alpha) seen at the new and at the old place? local straight line under it, robust noise from the neighbourhood
import os,sys,json; os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np; F=json.load(open('final.json')); os.chdir('../lens'); sys.path.insert(0,'.'); from zq import *
def sn(k,z):
    x,f,e,r,b=load(k); u=np.log(x/(.6565*(1+z))); i=abs(u)<.022; c=(abs(u)>.045)&(abs(u)<.16)
    if i.sum()<1 or c.sum()<8: return None
    p=np.polyfit(u[c],f[c],1); R=f-np.polyval(p,u); s=max(1.4826*np.median(abs(R[c]-np.median(R[c]))),np.median(e[c])); n=i.sum(); return round(float(np.mean(R[i])/s*n**.5),1),int(n)
o={}
for k in('wrong','right'):
    for r in F[k]: o[r['id']]=(sn(r['id'],r['za']),sn(r['id'],r['zp']))
json.dump(o,open('../zaudit/hasn.json','w')); W=F['wrong']; bad=[r for r in W if not o[r['id']][0] or o[r['id']][0][0]<5]
print('hydrogen at new place: median',np.median([o[r['id']][0][0] for r in W if o[r['id']][0]]),'below 5:',len(bad)); print('hydrogen at OLD place: median',np.median([o[r['id']][1][0] for r in W if o[r['id']][1]]),'above 5:',[(r['id'],r['name'],o[r['id']]) for r in W if o[r['id']][1] and o[r['id']][1][0]>5])
for r in sorted(bad,key=lambda r:r['id']): print(r['id'],r['name'],r['zp'],'->',round(r['za'],3),'W',round(r['W']),'Ha new/old',o[r['id']],'DR20',r['sdss20'],'NED',[(a[0],a[1]) for a in r['ned']])
D=[(r['W'],o[r['id']][0]) for r in W if r['sdss20']]
