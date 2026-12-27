# the pair's dips in the model, measured exactly as in the data (same template, 30-minute exposures): depth and time of every 5th pair of dips 2015-2040, every dip 2019.5-2025
from tb import *
v=np.load('tbm_1.npz')['best'];T0=60469.56245;Ph=6.0531/2
def tr(x,t0,D,q): return np.clip((D/2-abs(x-t0))/(D/2*(1-q)),0,1)
n=np.arange(int((57023-T0)/Ph),int((66154-T0)/Ph));y=2000+(T0+n*Ph-51544.5)/365.25;k=((y>2019.4)&(y<2025))|(n%10<2);n=n[k];x=np.arange(-.42,.421,20/1440);T=(T0+n[:,None,None]*Ph+x[None,:,None]+np.array([-10,0,10])/1440).ravel();o=np.argsort(T,kind='stable');p=path(v,T[o]);L=np.empty(len(T))
q=p.copy();L[o]=(light(p,v[3:6],np.array([v[6],v[7],1-v[6]-v[7]]))+v[10])/(1+v[10]);L=L.reshape(len(n),len(x),3).mean(2);S=np.empty(len(T));S[o]=np.minimum(np.hypot(*(p[:,0,:2]-p[:,2,:2]).T)-v[3],np.hypot(*(p[:,1,:2]-p[:,2,:2]).T)-v[4])-v[5];S=S.reshape(len(n),-1).min(1)
A=np.stack([np.ones_like(x),x,x*x],1);Pr=np.eye(len(x))-A@np.linalg.pinv(A);g=np.arange(-.15,.151,.002);M=np.array([Pr@tr(x,a,.2,.2) for a in g]);F=L@Pr;num=-(F@M.T);den=(M*M).sum(1);c=-num**2/den;j=c.argmin(1);t0=g[j];d=num[np.arange(len(n)),j]/den[j];ok=(S>0)&(num.max(1)>0);np.savez('tbdepth.npz',t=T0+n[ok]*Ph,par=n[ok]%2,d=d[ok],s=t0[ok]);print(len(n),ok.sum())
