import numpy as np,datetime as dt,math
S=np.load('DATA/s.npz'); d,m,t=S['d'],S['m'],S['t'].astype(float); a=dt.date(2019,1,1).toordinal(); k=d>=a; d,m,t=d[k],m[k],t[k]; rng=np.random.default_rng(2)
yr=np.array([dt.date.fromordinal(int(x)).year for x in d]); mo=np.array([dt.date.fromordinal(int(x)).month for x in d])
# expected typed share per object from year x month-of-year smooth: use share in +-45 days (removes season and growth)
def expd(d,t,h=45):
    o=np.argsort(d); D=d[o]; c=np.r_[0,np.cumsum(t[o])]; lo=np.searchsorted(D,d-h,'left'); hi=np.searchsorted(D,d+h,'right'); return (c[hi]-c[lo])/(hi-lo)
JD0=dt.date(2000,1,6).toordinal()+.76   # new moon 6 Jan 2000 18:14 UT
ph=((d+.3-JD0)/29.530589)%1            # 0 new, .5 full
q=(m>=17)&(m<=19); e=expd(d[q],t[q]); P=ph[q]; T=t[q]; Y=yr[q]
def amp(P): 
    A=np.c_[np.cos(2*np.pi*P),np.sin(2*np.pi*P)]*e[:,None]; y=T-e; c,*_=np.linalg.lstsq(A,y,rcond=None); return np.hypot(*c),(np.arctan2(c[1],c[0])/2/np.pi)%1
A0,p0=amp(P); sh=[]
for _ in range(2000): s=rng.random(9); sh.append(amp((P+s[Y-2019])%1)[0])
print('MOON n',q.sum(),'typed',T.mean().round(3),'amplitude',A0.round(4),'highest at phase',p0.round(2),'chance',np.mean(np.array(sh)>=A0),'95% of shuffles',np.percentile(sh,95).round(3))
for i in range(8): w=(P>=i/8)&(P<(i+1)/8); print(' phase',i/8,w.sum(),'ratio',(T[w].sum()/e[w].sum()).round(3),'+-',round(math.sqrt(T[w].sum())/e[w].sum(),3))
e=expd(d,t)
for L,nm in((7,'week'),(6,'6-day control'),(8,'8-day control')):
    b=(d%L); O=np.array([t[b==i].sum() for i in range(L)]); E=np.array([e[b==i].sum() for i in range(L)]); V=np.array([(e*(1-e))[b==i].sum() for i in range(L)]); c=((O-E)**2/V).sum(); C=[]
    from scipy.stats import chi2
    print(nm,(O/E).round(3),'chi2',c.round(1),'p',chi2.sf(c,L-1).round(4), '(day 1 = Monday)' if L==7 else '', 'err',(np.sqrt(V)/E).mean().round(3))
n=np.bincount(d%7,minlength=7); print('new lights per weekday (Sun=0)',n)
