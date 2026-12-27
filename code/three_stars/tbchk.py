# test on ZTF nights that were not in the fit: every passage 2018-2026 predicted by the best model; pictures inside and just outside
from tb import *
import fitx
z=np.load(sys.argv[1]);v=z['best'];C,Xu=load();used=set(np.round(Xu[:,0],5));A=fitx.expo(json.load(open(f'lc/{ID}.json')));A=A[A[:,3]<2];A=A[np.argsort(A[:,0])];p=path(v,A[:,0]);ph3=None
m=np.empty(len(A));pc=np.empty(len(A))
for fi,sc in((0,v[9]),(1,v[8])):
    k=A[:,3]==fi;m[k]=light(p[k],v[3:6],np.array([v[6]*sc,v[7]*sc,1-(v[6]+v[7])*sc]))
sep=np.minimum(np.hypot(*(p[:,0,:2]-p[:,2,:2]).T)-v[3],np.hypot(*(p[:,1,:2]-p[:,2,:2]).T)-v[4])-v[5];new=np.array([round(t,5) not in used for t in A[:,0]]);f=10**(-.4*A[:,1]);e=np.hypot(A[:,2],.01)
print('ZTF pictures',len(A),'not in the fit',new.sum())
k=(sep<0);print('inside a predicted passage:',k.sum(),'of these not in the fit',(k&new).sum())
for t,ff,mm,ee,n,fi in zip(A[k,0],f[k],m[k],e[k],new[k],A[k,3]): print('%.3f %s seen %.3f +- %.3f model %.3f %s %s'%(t,'gr'[int(fi)],ff,ee,mm,'NEW' if n else '',str(np.datetime64('1858-11-17')+np.timedelta64(int(t),'D'))))
d=f<1-4*e;print('dark pictures (4 sigma) outside every predicted passage and dip:',(d&(m>.995)).sum(),[(round(t,2),round(x,3)) for t,x in zip(A[d&(m>.995),0],f[d&(m>.995)])][:12])
H=[path(v,A[:,0],h) for h in(.0125,)];print('step error between .025 and .0125 days (solar radii):',abs(H[0]-p).max())
