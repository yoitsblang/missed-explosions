# shape of the violet nitrogen band and the atomic lines in every exposure of the storm nights
import glob,numpy as np,json; from astropy.io import fits; from datetime import datetime,timedelta
R=[]
Q=[]
def load(f):
    p,m,fi=f.replace('\\','/').split('/')[1][2:-5].split('_')
    for x in fits.open(f)[4:]:
        if x.name[0]!='B': continue
        L=10**x.data['loglam'].astype(float); o=np.argsort(L); t=datetime(1858,11,17)+timedelta(seconds=float(x.header['TAI-BEG'])); yield t,int(p),int(fi),L[o],x.data['sky'].astype(float)[o]
E={}
for f in sorted(glob.glob('ex/s_*.fits')):
    for t,p,fi,L,s in load(f): E.setdefault((t,p),{})[fi]=(L,s)
g=np.arange(3800,5300,1.)
def mean(k): return np.mean([np.interp(g,*v) for v in E[k].values()],0)
quiet=[k for k in E if datetime(2001,4,1,8)<k[0]<datetime(2001,4,1,10)]; q=np.mean([mean(k) for k in quiet],0); cq=np.median(q[(g>5210)&(g<5290)]); out=[]
print('time plate | 391 head | tail 3850-3903 / head | 428 head | 428/391 | tail 4215-4266/head | N II 5002-5007 | O II 4640-4655 | O II 4070-78 | N I 5199')
for k in sorted(E):
    if not(k[0].isoformat()[:10] in('2001-03-31','2001-04-01','2004-11-08')): continue
    s=mean(k); d=s-q*np.median(s[(g>5210)&(g<5290)])/cq; 
    def a(x,y,c1,c2,c3=None,c4=None):
        j=(g>c1)&(g<c2); j|=((g>c3)&(g<c4)) if c3 else False; return (d[(g>=x)&(g<=y)]-np.median(d[j])).sum()
    h=a(3905,3918,3922,3930); tl=a(3850,3903,3922,3930); h2=a(4268,4282,4284,4300); t2=a(4215,4266,4284,4300); r=dict(t=k[0].isoformat()[:16],p=k[1],head=h,tail=tl,head428=h2,tail428=t2,N2=a(5000,5009,4985,4996,5012,5025),O2=a(4640,4656,4622,4634,4660,4672),O2b=a(4068,4080,4055,4062,4085,4095),N1=a(5194,5206,5180,5190,5210,5220)); out.append(r)
    print(r['t'][5:],k[1],'%6.0f %6.2f  %5.0f %5.2f %6.2f | %4.0f %4.0f %4.0f %5.0f'%(h,tl/h,h2,h2/h,t2/h2 if h2>40 else np.nan,r['N2'],r['O2'],r['O2b'],r['N1']))
json.dump(out,open('band.json','w'))
