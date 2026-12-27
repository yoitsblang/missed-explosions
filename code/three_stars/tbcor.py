# corrected depths: red light (ZTF r), TESS band without and with foreign light, for both solutions; and how much of the cost gap is the tilt prior
from tbf import *
import csv
z=[np.load('tbm_1.npz')['best'],np.load('tbm_2.npz')['best']]
R=list(csv.DictReader(open('../../three_stars/forecast.csv')));print(list(R[0]))
def dep(v,t0,sc):
    T=np.arange(t0-.35,t0+.35,1/1440);p=path(v,T);L=light(p,v[3:6],np.array([v[6]*sc,v[7]*sc,1-(v[6]+v[7])*sc]))
    # only while the bright star is involved
    return T,L,p
def one(v,t0,sc):
    T,L,p=dep(v,t0,sc);s=np.minimum(np.hypot(*(p[:,0,:2]-p[:,2,:2]).T)-v[3],np.hypot(*(p[:,1,:2]-p[:,2,:2]).T)-v[4])-v[5];k=np.where(s<0)[0];j=k[L[k].argmin()];return T[j],100*(1-L[j])
for r in R:
    t=float(r['middle_MJD_TDB_at_Sun'] if 'middle_MJD_TDB_at_Sun' in r else r[[k for k in r if 'MJD' in k][0]]);o=[]
    for v in z:
        a=one(v,t,1.);b=one(v,t,v[8]);c=one(v,t,v[9]);d=v[10];o+=['%.1f'%a[1],'%.1f'%(a[1]/(1+d)),'%.1f'%b[1],'%.1f'%c[1]]
    print(list(r.values())[:3],'| best: TESS, TESS raw, red, green',o[:4],'| second',o[4:])
for v in z:
    r,fu,mz,pr=F.res(v,True);pr=np.array(pr);print('cost %.1f'%(r**2).sum(),'priors %.1f'%(pr**2).sum(),'tilt prior %.2f'%pr[10]**2,'dil',round(v[10],4),'qr',round(v[8],3))
w=csv.writer(open('../../three_stars/forecast_depths_2026-12-27.csv','w',newline=''));w.writerow('middle_UT_at_Earth bright_star red_best green_best TESS_band_best TESS_raw_best red_second green_second TESS_band_second TESS_raw_second'.split())
for r in R:
    t=float(r['middle_MJD_TDB_at_Sun']);o=[]
    for v in z: a=one(v,t,1.)[1];o+=['%.1f'%one(v,t,v[8])[1],'%.1f'%one(v,t,v[9])[1],'%.1f'%a,'%.1f'%(a/(1+v[10]))]
    w.writerow([r['middle_UT_at_Earth'],r['bright_star']]+o)
