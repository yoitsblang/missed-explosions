# where was every known asteroid at the minute of each register entry?  RKN4 with sun, planets, moon (DE440) from the MPC orbits (epoch 2026-06-09). -> hits_<tag>.npy
import sys,time,numpy as np,numba as nb; sys.path.insert(0,'../../'); import spk
nb.set_num_threads(3); T0=2461200.5; GM=spk.GMP; C=173.1446326846693; tag=sys.argv[1]; shift=float(sys.argv[2]) if len(sys.argv)>2 else 0.   # shift: control, days added to all times
c=np.load('../../data/cat.npy'); a,e,i,Om,w,M,H,opp=c.T[:8]; q=a*(1-e); ap=a*(1+e); 
qq=np.maximum(q,1.02); vb=H+5*np.log10(qq*np.maximum(qq-1,.05)); ok=(e<.98)&(H<40)&(opp>=2); mb=ok&(q>1.6)&(vb<21.8); ne=ok&(q<=1.6)&(vb<22)
D2=np.pi/180; EPS=84381.448/3600*D2
def state(k):
    A,E0,I,O,W,m=a[k],e[k],i[k]*D2,Om[k]*D2,w[k]*D2,M[k]*D2; mu=GM[0]; E=m+E0*np.sin(m)
    for _ in range(60): E=E-(E-E0*np.sin(E)-m)/(1-E0*np.cos(E))
    n=np.sqrt(mu/A**3); r=A*(1-E0*np.cos(E)); x=A*(np.cos(E)-E0); y=A*np.sqrt(1-E0**2)*np.sin(E); vx=-A*A*n*np.sin(E)/r; vy=A*A*n*np.sqrt(1-E0**2)*np.cos(E)/r
    cO,sO,cw,sw,ci,si=np.cos(O),np.sin(O),np.cos(W),np.sin(W),np.cos(I),np.sin(I); P=np.array([cO*cw-sO*sw*ci,sO*cw+cO*sw*ci,sw*si]); Q=np.array([-cO*sw-sO*cw*ci,-sO*sw+cO*cw*ci,cw*si]); X=(P*x+Q*y).T; V=(P*vx+Q*vy).T
    R=np.array([[1,0,0],[0,np.cos(EPS),-np.sin(EPS)],[0,np.sin(EPS),np.cos(EPS)]]); return X@R.T,V@R.T
@nb.njit(parallel=True,fastmath=True,cache=True)
def acc(X,P,GM,A):
    for p in nb.prange(len(X)):
        a0=a1=a2=0.
        for j in range(11):
            d0=P[j,0]-X[p,0]; d1=P[j,1]-X[p,1]; d2=P[j,2]-X[p,2]; s=d0*d0+d1*d1+d2*d2; s=GM[j]/(s*np.sqrt(s)); a0+=s*d0; a1+=s*d1; a2+=s*d2
        A[p,0]=a0; A[p,1]=a1; A[p,2]=a2
@nb.njit(parallel=True,fastmath=True,cache=True)
def lin(X,V,A,h,k1,k2,Y):
    for p in nb.prange(len(X)):
        for j in range(3): Y[p,j]=X[p,j]+k1*h*V[p,j]+k2*h*h*A[p,j]
@nb.njit(parallel=True,fastmath=True,cache=True)
def fin(X,V,A,B,D,h):
    for p in nb.prange(len(X)):
        for j in range(3): X[p,j]+=h*V[p,j]+h*h/6*(A[p,j]+2*B[p,j]); V[p,j]+=h/6*(A[p,j]+4*B[p,j]+D[p,j])
@nb.njit(parallel=True,fastmath=True,cache=True)
def match(X,V,A,o,sd,t,te,ue,Ee,lim,wd,brute,out,no,mx):
    # entries te near step time t; o = order of asteroids by sine of declination, sd = sorted values
    for n in nb.prange(len(te)):
        if brute: l,r=0,len(o)
        else:
            z=ue[n,2]; l=np.searchsorted(sd,z-wd); r=np.searchsorted(sd,z+wd)
        dt=te[n]-t; c=0
        for m in range(l,r):
            p=o[m]; d0=X[p,0]+V[p,0]*dt+.5*A[p,0]*dt*dt-Ee[n,0]; d1=X[p,1]+V[p,1]*dt+.5*A[p,1]*dt*dt-Ee[n,1]; d2=X[p,2]+V[p,2]*dt+.5*A[p,2]*dt*dt-Ee[n,2]
            s=np.sqrt(d0*d0+d1*d1+d2*d2)
            if d0*ue[n,0]+d1*ue[n,1]+d2*ue[n,2]<.99999*s: continue
            y=s/173.1446326846693; d0-=(V[p,0]+A[p,0]*dt)*y; d1-=(V[p,1]+A[p,1]*dt)*y; d2-=(V[p,2]+A[p,2]*dt)*y; s=np.sqrt(d0*d0+d1*d1+d2*d2)
            c0=d0/s-ue[n,0]; c1=d1/s-ue[n,1]; c2=d2/s-ue[n,2]
            if c0*c0+c1*c1+c2*c2<lim*lim and c<mx: out[n,c,0]=p; out[n,c,1]=s; out[n,c,2]=d0/s; out[n,c,3]=d1/s; out[n,c,4]=d2/s; out[n,c,5]=V[p,0]; out[n,c,6]=V[p,1]; out[n,c,7]=V[p,2]; c+=1
        no[n]=c
def run(sel,h,name,lim=20/206265.,brute=False):
    ix=np.where(sel)[0]; X,V=state(ix); P,VP=spk.pl(T0); X=X+P[0]; V=V+VP[0]; print(name,len(ix),flush=True); Z=np.load('ent.npz')['e']; jt=Z[:,0]+shift+69.18/86400; ue=np.column_stack([np.cos(Z[:,2]*D2)*np.cos(Z[:,1]*D2),np.cos(Z[:,2]*D2)*np.sin(Z[:,1]*D2),np.sin(Z[:,2]*D2)])
    od=np.argsort(jt); js=jt[od]; A=np.zeros_like(X); B=np.zeros_like(X); D=np.zeros_like(X); Y=np.zeros_like(X); res=[]; ts=time.time()
    def do(t,lo,hi):
        a0,b0=np.searchsorted(js,[lo,hi]); 
        if a0==b0: return
        S=od[a0:b0]; te=jt[S]; Ee=np.array([spk.pl(x)[0][3] for x in te]); E0=spk.pl(t)[0][3]
        if brute: o=np.arange(len(X)); sd=np.zeros(1)
        else: G=X-E0; s=G[:,2]/np.sqrt((G**2).sum(1)); o=np.argsort(s); sd=s[o]
        out=np.zeros((len(S),12,8)); no=np.zeros(len(S),np.int64); match(X,V,A,o,sd,t,te,ue[S],Ee,lim,.03,brute,out,no,12)
        for n in np.nonzero(no)[0]:
            for c in range(no[n]): z=out[n,c]; u=ue[S[n]]; res.append((S[n],ix[int(z[0])],z[1],*(z[2:5]-u),*z[5:8],*(X[int(z[0])]+V[int(z[0])]*(te[n]-t)-spk.pl(te[n])[0][0])))
    # forward from T0 (entries after June 2026), then back
    X0,V0=X.copy(),V.copy()
    for sg,end in((1,js[-1]+h),(-1,js[0]-h)):
        X[:]=X0; V[:]=V0; t=T0; H1=sg*h; P,_=spk.pl(t); acc(X,P,GM,A); k=0
        while (t-end)*sg<0:
            if sg==1: do(t,t-(h/2 if k else 0),t+h/2)
            else: do(t,t-h/2,t+(h/2 if k else 0))
            lin(X,V,A,H1,.5,.125,Y); acc(Y,spk.pl(t+H1/2)[0],GM,B); lin(X,V,B,H1,1.,.5,Y); acc(Y,spk.pl(t+H1)[0],GM,D); fin(X,V,A,B,D,H1); t+=H1; acc(X,spk.pl(t)[0],GM,A); k+=1
            if k%50==0: print(name,sg,round(t),len(res),round(time.time()-ts),'s',flush=True)
    np.save(f'hits_{name}_{tag}.npy',np.array(res)); print(name,'END',len(res),flush=True)
if __name__=='__main__':
    if len(sys.argv)>3: rest=(e<.98)&(H<40)&~mb&~ne; run(rest&(q<=1.6)&(vb<24.5),1.,'rn',brute=True); run(rest&(q>1.6)&(vb<24.5),4.,'rm')
    else: run(ne,1.,'ne',brute=True); run(mb,4.,'mb')
