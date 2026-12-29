# is a star hiding in it? WISE and 2MASS colours, and the sodium pair 8185/8197 of red dwarfs, for every entry of the table
import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import json,numpy as np,fit; from scipy.ndimage import median_filter
O=json.load(open('nir.json'));D=json.load(open('final.json')); X=10**fit.G; F=lambda s:float(s) if s and s.strip() else None; out=[]
def dip(f,w,a,b,c1,c2):
    i=(X>a)&(X<b)&(w>0); j=((X>c1)&(X<a)|(X>b)&(X<c2))&(w>0)
    if i.sum()<3 or j.sum()<6: return 0,0
    p=np.polyfit(X[j]-a,f[j],1,w=w[j]**.5); m=np.polyval(p,X[i]-a); ew=((1-f[i]/m)).mean()*(b-a); return ew,((m-f[i])*w[i]).sum()/np.sqrt(w[i].sum())
for o in D:
    r=O.get(str(o['_n'])) or {}; wi=(r.get('wi') or [None])[0]; tm=(r.get('tm') or [None])[0]; w12=F(wi[0])-F(wi[2]) if wi and F(wi[0]) and F(wi[2]) else None; jk=F(tm[0])-F(tm[4]) if tm and F(tm[1]) and F(tm[5]) else None
    f,w=fit.spec(o['desi_targetid']); na=dip(f,w,8175,8205,8130,8250); ca=dip(f,w,8535,8550,8505,8580); ca2=dip(f,w,8655,8672,8620,8700); nd=dip(f,w,5885,5902,5850,5935)
    out.append(dict(n=o['_n'],z=o['z'],g=o['grade'],kind=o['kind'],t=o['desi_type'],w12=w12,jk=jk,na=na[1],ca=min(ca[1],ca2[1]),nd=nd[1],naew=na[0],caew=ca[0])); 
json.dump(out,open('starck.json','w'),default=float)
s=[q for q in out if (q['w12'] is not None and q['w12']<.55) or q['ca']>5 or q['na']>7 or (q['jk'] is not None and q['jk']<.95 and (q['w12'] or 0)<.8)]
for q in sorted(s,key=lambda q:q['w12'] if q['w12'] is not None else 9): print(q['n'],q['z'],q['g'],q['kind'][:9],q['t'],'W12',q['w12'] and round(q['w12'],2),'J-K',q['jk'] and round(q['jk'],2),'Na %.1f Ca %.1f NaD %.1f'%(q['na'],q['ca'],q['nd']))
