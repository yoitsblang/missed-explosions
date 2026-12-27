# what do the random-start fits to early data say about the later passages? python tbblind_ev.py <cut> <seed>
from tbf import *
cut,seed=float(sys.argv[1]),sys.argv[2];z=np.load(f'tbblind_{int(cut)}_{seed}.npz');o=np.argsort(z['c']);vb=np.load('tbm_1.npz')['best']
T=np.arange(cut,61000,5/1440)
def ev(v,T):
    p=path(v,T);L=light(p,v[3:6],np.array([v[6],v[7],1-v[6]-v[7]]));s=np.minimum(np.hypot(*(p[:,0,:2]-p[:,2,:2]).T)-v[3],np.hypot(*(p[:,1,:2]-p[:,2,:2]).T)-v[4])-v[5];n=np.diff(np.r_[0,(s<0).astype(int),0]);return [(T[a+L[a:b].argmin()],1-L[a:b].min()) for a,b in zip(np.where(n==1)[0],np.where(n==-1)[0]) if 1-L[a:b].min()>.01]
R=ev(vb,T);print('cut',cut,'starts that reached stage 2:',len(o),'costs',np.sort(z['c'])[:8].round(1))
for r in o[:3]:
    v=z['v'][r];Q=ev(v,T);print('cost %.1f'%z['c'][r],'Oin %.2f cin %.3f'%(v[16],v[15]),'masses',v[:3].round(3))
    for t,d in R:
        m=min(Q,key=lambda e:abs(e[0]-t)) if Q else (np.nan,np.nan);print('   passage %.3f %.1f %%  predicted %.3f %.1f %%  off by %.0f min'%(t,100*d,m[0],100*m[1],(m[0]-t)*1440))
