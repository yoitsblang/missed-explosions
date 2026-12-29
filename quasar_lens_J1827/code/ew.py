# strength of the H-alpha line (rest equivalent width) in the control quasars, same data, same fit
import json; from zq import *
def ew(n,z,cont_uJy=None):
    x,f,e,r,b=load(n); k,s=clean(x,f,e,r); x,f,e,r=x[k],f[k],e[k]*s,r[k]; B=cont(x); T,nm=lines(x,r,z)
    if 'Ha' not in nm: return None
    A=np.hstack([B,-B,T])/e[:,None]; c,_=nnls(A,f/e,maxiter=9000); K=B.shape[1]; l=.6565*(1+z); C=float((cont(np.array([l]))@(c[:K]-c[K:2*K]))[0]); i=nm.index('Ha'); R0=float(np.median(r[abs(x/l-1)<.03])); s=l*np.hypot(1/R0,5000/299792.)/2.355; F=c[2*K+i]*s*2.5066
    far=(abs(x/l-1)<.05).sum(); cv=np.linalg.pinv(A[:,2*K:].T@A[:,2*K:]); return F,C,F/(cont_uJy or C)/(1+z)*1e4,far,c[2*K+i]/np.sqrt(cv[i,i])
R=[]
for q in json.load(open('spx/ctl.json')):
    v=ew(q['id'],q['z'])
    if v and v[4]>4: R.append((v[2],q['id'],q['z'],round(v[1]),round(v[4],1)))
R.sort(); print('controls with the line above 4 errors:',len(R)); print([round(r[0]) for r in R]); print('median',round(float(np.median([r[0] for r in R]))))
F,C,E,_,_=ew('J1827',1.357); print('J1827 line %.1f uJy um; against all light (%.0f uJy): %.0f A; against quasar light only 85/100/130/160 uJy:'%(F,C,E),[round(F/c/2.357*1e4) for c in(85,100,130,160)])
