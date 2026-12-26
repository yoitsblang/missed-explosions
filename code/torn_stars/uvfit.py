import json,csv,numpy as np
from scipy.optimize import curve_fit
R='../../'
M=[(float(r['mjd']),r['filter'],float(r['extra_light_microjansky']),float(r['error_microjansky'])) for r in csv.DictReader(open(R+'measurements.csv',encoding='utf8')) if r['ztf_object']=='ZTF20abluzvg']
import datetime as D
mj=lambda s:(D.date.fromisoformat(s)-D.date(1858,11,17)).days
O=json.load(open('uv20.json')); WL={'uw2':2055,'um2':2246,'uw1':2580,'uuu':3467,'ubb':4349,'g':4770,'r':6420,'i':7970}
# Galactic dust: A/E(B-V) (Cardelli / Schlafly for ZTF): 
A={'uw2':8.2,'um2':8.6,'uw1':6.4,'uuu':4.9,'ubb':4.1,'g':3.45,'r':2.4,'i':1.75}
def bb(l,T,k,z): l0=l/(1+z); x=1.4388e8/(l0*T); return k*1e12/l0**3/(np.exp(x)-1)
print([m for m in M if 59090<m[0]<59230])
for EBV in (.05,):
  for z in (0.87,0.6,1.1):
    for name,(i0,i1) in {'10-21 Oct':(1,3),'27 Oct-9 Nov':(4,7),'19-29 Nov':(8,9)}.items():
        P=[]; e=[o for o in O if i0<=int(o[0][-1])<=i1]; t0=np.mean([mj(o[2]) for o in e])
        for b in ('uw2','um2','uw1','uuu','ubb'):
            L=[o for o in e if o[1]==b]; 
            if not L: continue
            w=np.array([1/o[5]**2 for o in L]); f=(np.array([o[4] for o in L])*w).sum()/w.sum(); P.append((b,f,np.hypot(w.sum()**-.5,.05*f)))
        for b in 'gr':
            L=[m for m in M if m[1]==b and abs(m[0]-t0)<12]
            if L: w=np.array([1/max(m[3],.5)**2 for m in L]); f=(np.array([m[2] for m in L])*w).sum()/w.sum(); P.append((b,f,np.hypot(w.sum()**-.5,.04*f)))
        l=np.array([WL[p[0]] for p in P],float); y=np.array([p[1]*10**(.4*A[p[0]]*EBV) for p in P]); s=np.array([p[2]*10**(.4*A[p[0]]*EBV) for p in P])
        out=''
        for nm,q in (('all',l>0),('no Ly-a forest (rest >1216)',l/(1+z)>1290)):
            try:
                c,v=curve_fit(lambda l,T,k:bb(l,T,k,z),l[q],y[q],p0=(18000,1),sigma=s[q],absolute_sigma=True,maxfev=20000); chi=(((y[q]-bb(l[q],*c,z))/s[q])**2).sum(); out+=f' | {nm}: T={c[0]:.0f}±{v[0,0]**.5:.0f} K chi2 {chi:.1f}/{q.sum()-2}'
            except Exception as x: out+=' | '+repr(x)[:40]
        print('z',z,name,{p[0]:round(p[1],1) for p in P},out)
