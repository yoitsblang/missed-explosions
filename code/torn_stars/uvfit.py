# corrected temperature fits for ZTF20abluzvg: ZTF light corrected for dust ONCE, 3 arcsec circle with aperture correction (keeps out the star 3.9" away), all nine Swift visits, rest-frame below 1290 A left out
import glob,json,csv,numpy as np,datetime as D
from scipy.optimize import curve_fit
import uv20
from fitsmin import hdus
ra,de=262.184041,25.549384
AC={'uw2':1.17,'um2':1.15,'uw1':1.15,'uuu':1.13,'ubb':1.13,'uvv':1.13}; SL={'uw2':1.10,'um2':1.10,'uw1':1.10,'uuu':1.05,'ubb':1.05,'uvv':1.05}  # 3"->5" and loss of sensitivity by 2020 (approx.; both varied below)
A={'uw2':8.2,'um2':8.6,'uw1':6.4,'uuu':4.9,'ubb':4.1,'g':3.17,'r':2.27,'i':1.69}; WL={'uw2':2055,'um2':2246,'uw1':2580,'uuu':3467,'ubb':4349,'g':4770,'r':6420,'i':7970}
E=.0584
O=[]
for f in sorted(glob.glob('swift/sw00013749*_sk.img.gz')):
    for R in (3,5):
        r=uv20.obs(f,ra,de,R)
        if r: O.append((int(f[17:19]) if f[17:19].isdigit() else f,R)+r)
        elif R==5: print('none',f)
print(len([o for o in O if o[1]==5]),O[:2])
mj=lambda s:(D.date.fromisoformat(s)-D.date(1858,11,17)).days
Z={}
for b in 'gri':
    v=np.array(sorted((r['mjd'],r['flux']*.3631,r['err']*.3631) for r in json.load(open(f'../../holes/fp_abluzvg_z{b}.json')).values())); q=(v[:,0]<58960)|(v[:,0]>60000); c=np.average(v[q,1],weights=v[q,2]**-2.); print(b,'zero',round(c,2),'pts',[(round(t,1),round(y-c,1),round(e,1)) for t,y,e in v if 59125<t<59190]); Z[b]=[(t,y-c,e) for t,y,e in v]
def bb(l,T,k,z): l0=l/(1+z); return k*1e12/l0**3/(np.exp(1.4388e8/(l0*T))-1)
for R in (5,3):
  for sl in (0,1):
    for z in (.87,.74,1.05):
      for nm,(i0,i1,a,b1) in {'10-21 Oct':(1,3,59130,59146),'27 Oct-9 Nov':(4,7,59148,59163),'19-29 Nov':(8,9,59170,59185)}.items():
        P=[]
        for b in ('uw2','um2','uw1','uuu','ubb'):
            L=[o for o in O if o[1]==R and o[2]==b and i0<=o[0]<=i1]
            if not L: continue
            w=np.array([o[4] for o in L],float); f=sum(o[5]*o[4] for o in L)/w.sum(); e=np.sqrt(sum((o[6]*o[4])**2 for o in L))/w.sum(); k=(AC[b] if R==3 else 1)*(SL[b] if sl else 1); P.append((b,f*k,np.hypot(e*k,.05*f*k)))
        for b in 'gri':
            L=[(y,e) for t,y,e in Z[b] if a<=t<=b1]
            if L: w=np.array([e**-2 for y,e in L]); f=sum(y*q for (y,e),q in zip(L,w))/w.sum(); P.append((b,f,np.hypot(w.sum()**-.5,.05*abs(f))))
        l=np.array([WL[p[0]] for p in P],float); d=np.array([10**(.4*A[p[0]]*E) for p in P]); y=np.array([p[1] for p in P])*d; s=np.array([p[2] for p in P])*d; q=l/(1+z)>1290
        try:
            c,v=curve_fit(lambda l,T,k:bb(l,T,k,z),l[q],y[q],p0=(20000,1),sigma=s[q],absolute_sigma=True,maxfev=20000); print(f'R{R} loss{sl} z{z} {nm:13s} T={c[0]:.0f}±{v[0,0]**.5:.0f} chi2 {(((y[q]-bb(l[q],*c,z))/s[q])**2).sum():.1f}/{q.sum()-2}',{p[0]:(round(p[1],1),round(p[2],1)) for p in P} if z==.87 else '')
        except Exception as x: print(R,z,nm,repr(x)[:60])
json.dump(O,open('uv20_35.json','w'))
