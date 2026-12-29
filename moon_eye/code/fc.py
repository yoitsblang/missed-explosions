import numpy as np,datetime as dt
A=np.load('DATA/n.npy'); n,f=A[:,0],A[:,1]; a=dt.date(2016,1,1).toordinal(); T=np.arange(len(n))+a; JD0=dt.date(2000,1,6).toordinal()+.76; S=29.530589
fm=[JD0+S*(k+.5) for k in range(190,345)]; day=lambda x:dt.date.fromordinal(int(np.floor(x)))
print([str(day(x)) for x in fm if dt.date(2026,12,1)<=day(x)<=dt.date(2027,7,1)])
def q(x,arr):  # nights full-5..full against the 29 nights around
    i=int(np.floor(x))-a; w=arr[i-5:i+1]; c=arr[i-14:i+16]; return w.mean()/c.mean() if i-14>=0 and i+16<=len(arr) and c.sum()>50 else None
for nm,arr in(('all',n),('fainter than 19.5',f)):
    V=[(day(x),q(x,arr)) for x in fm]; V=[v for v in V if v[1] is not None and v[0].year>=2018]; r=np.array([v[1] for v in V]); print(nm,'moons',len(r),'median',np.median(r).round(2),'below .6:',(r<.6).sum(),'below .8',(r<.8).sum(),'below 1',(r<1).sum(),'max',r.max().round(2),[ (str(d),round(float(x),2)) for d,x in V if x>.8]); print('  last 12',[round(float(x),2) for _,x in V[-12:]])
# control: the same with a fake moon
for S2 in (25.3,33.7,27.0,36.1): 
    F=[JD0+S2*(k+.5) for k in range(int(5800/S2)+1,int((T[-1]-JD0)/S2))]; r=np.array([v for v in (q(x,n) for x in F) if v]); print('fake moon',S2,len(r),np.median(r).round(2),'below .8',(r<.8).mean().round(2))
import pickle
