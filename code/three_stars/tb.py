# three stars under their own gravity (no shortcuts): positions step by step (RK4), light travel time, discs with dark rims, fitted to TESS + ZTF + Gaia orbit
import numpy as np,json,sys,time
from numba import njit
ID=2272770494020883328;G=4*np.pi**2*215.032**3/365.25**2;CL=299792.458*86400/695700.;EP=60469.56
NM=['mA','mB','mC','RA','RB','RC','fA','fB','qr','qg','dil','Pin','Tin','hin','kin','cin','Oin','P','t1','ecw','esw','ci']
@njit(cache=True)
def kep(P,Tc,h,k,ci,Om,m,t):
    """state of the relative orbit at time t; Tc: the second body is straight behind the first (u=90 deg, z most negative)"""
    e=np.hypot(h,k);w=np.arctan2(k,h) if e>0 else 0.;a=(G*m*(P/2/np.pi)**2)**(1/3);nu=np.pi/2-w;E=2*np.arctan(np.sqrt((1-e)/(1+e))*np.tan(nu/2));M=E-e*np.sin(E)+2*np.pi*(t-Tc)/P;E=M
    for _ in range(30): E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    c,s=np.cos(E),np.sin(E);n=2*np.pi/P;b=np.sqrt(1-e*e);X=a*(c-e);Y=a*b*s;D=n*a/(1-e*c);VX=-D*s;VY=D*b*c;cw,sw=np.cos(w),np.sin(w)
    o=np.zeros(6);si=np.sqrt(1-ci*ci);cO,sO=np.cos(Om),np.sin(Om)
    for q,(x,y) in enumerate(((X,Y),(VX,VY))):
        p=cw*x-sw*y;r=sw*x+cw*y;yy=r*ci;o[3*q]=cO*p-sO*yy;o[3*q+1]=sO*p+cO*yy;o[3*q+2]=-r*si
    return o
@njit(cache=True)
def start(v):
    mA,mB,mC=v[0],v[1],v[2];m=mA+mB;r=kep(v[11],v[12],v[13],v[14],v[15],v[16],m,EP);R=kep(v[17],v[18],v[19],v[20],v[21],0.,m+mC,EP);s=np.zeros((3,6));f=mC/(m+mC)
    for i in range(6): c=-f*R[i];s[2,i]=(1-f)*R[i];s[0,i]=c-mB/m*r[i];s[1,i]=c+mA/m*r[i]
    return s
@njit(cache=True,fastmath=True)
def acc(s,m,o):
    for i in range(3):
        for k in range(3): o[i,k]=s[i,k+3];o[i,k+3]=0.
    for i in range(3):
        for j in range(i+1,3):
            dx=s[j,0]-s[i,0];dy=s[j,1]-s[i,1];dz=s[j,2]-s[i,2];q=G/(dx*dx+dy*dy+dz*dz)**1.5
            o[i,3]+=q*m[j]*dx;o[i,4]+=q*m[j]*dy;o[i,5]+=q*m[j]*dz;o[j,3]-=q*m[i]*dx;o[j,4]-=q*m[i]*dy;o[j,5]-=q*m[i]*dz
@njit(cache=True,fastmath=True)
def path(v,T,H=.025):
    """places of the stars (n,3,3) at sorted times T, light travel time included"""
    m=v[:3].copy();out=np.zeros((len(T),3,3));k1=np.zeros((3,6));k2=np.zeros((3,6));k3=np.zeros((3,6));k4=np.zeros((3,6));kn=np.zeros((3,6))
    for dr in (1,-1):
        s=start(v);t=EP;h=H*dr;j=np.searchsorted(T,EP) if dr==1 else np.searchsorted(T,EP)-1
        while 0<=j<len(T):
            acc(s,m,k1);acc(s+h/2*k1,m,k2);acc(s+h/2*k2,m,k3);acc(s+h*k3,m,k4);n=s+h/6*(k1+2*k2+2*k3+k4);tn=t+h
            if (T[j]-tn)*dr<=0:
                acc(n,m,kn)
                while 0<=j<len(T) and (T[j]-tn)*dr<=0:
                    x=(T[j]-t)/h;a=(1+2*x)*(1-x)**2;b=x*(1-x)**2*h;c=x*x*(3-2*x);d=x*x*(x-1)*h
                    for i in range(3):
                        z=a*s[i,2]+b*k1[i,2]+c*n[i,2]+d*kn[i,2]
                        for k in range(3): out[j,i,k]=a*s[i,k]+b*k1[i,k]+c*n[i,k]+d*kn[i,k]+(s[i,k+3]*(1-x)+n[i,k+3]*x)*z/CL
                    j+=dr
            s=n;t=tn
    return out
@njit(cache=True,fastmath=True)
def cov1(d,R,r):
    if d>=R+r: return 0.
    if d<=r-R: return 1.
    if d<=R-r: return (r/R)**2
    a=np.arccos(min(1.,max(-1.,(d*d+r*r-R*R)/(2*d*r))));b=np.arccos(min(1.,max(-1.,(d*d+R*R-r*r)/(2*d*R))));s=.5*np.sqrt(max((-d+r+R)*(d+r-R)*(d-r+R)*(d+r+R),0.));return (r*r*a+R*R*b-s)/(np.pi*R*R)
# dark rim, linear law u=.55: star = 5 nested discs
_u=.55;_e=np.array([.35,.6,.8,.93,1.]);_mid=np.array([.2,.49,.71,.87,.97]);_I=1-_u*(1-np.sqrt(1-_mid**2));_w=np.append(_I[:-1]-_I[1:],_I[-1])*_e**2;_w/=_w.sum()
@njit(cache=True,fastmath=True)
def light(P,Ra,F,e=_e,w=_w):
    n=len(P);L=np.ones(n)
    for q in range(n):
        for i in range(3):
            h=0.
            for j in range(3):
                if i==j or P[q,j,2]<=P[q,i,2]: continue
                d=np.hypot(P[q,i,0]-P[q,j,0],P[q,i,1]-P[q,j,1])
                if d>=Ra[i]+Ra[j]: continue
                for k in range(len(e)): h+=w[k]*cov1(d,Ra[i]*e[k],Ra[j])
            L[q]-=F[i]*min(h,1.)
    return L
def load():
    import fitx
    z=np.load(f'tri_{ID}.npz');t,f,s=z['t'],z['f'],z['s'].astype(int);C=[];ev=(58652.47,59107.31,59335.41,60472.8,60474.28,60927.33,58813.605,59724.24,60636.225);Pi,T0=3.02655,60469.56245
    for x in np.unique(s):
        if x==24: continue
        m=(s==x)&np.isfinite(f)&(f>.3)&(f<1.4);tt,ff=t[m],f[m];o=np.argsort(tt);tt,ff=tt[o],ff[o];dt=np.median(np.diff(tt));k=max(1,int(round(20/1440/dt)));n=len(tt)//k*k;g=np.ptp(tt[:n].reshape(-1,k),1)<1.5*k*dt;tb=tt[:n].reshape(-1,k).mean(1)[g];fb=np.median(ff[:n].reshape(-1,k),1)[g] if k>2 else ff[:n].reshape(-1,k).mean(1)[g];ex=dt if k==1 else k*dt
        sg=1.4826*np.median(abs(np.diff(fb)))/2**.5;ok=abs(fb-np.median(fb))<.5;tb,fb=tb[ok],fb[ok];used=np.zeros(len(tb),bool)
        for e in ev:
            i=abs(tb-e)<3.2
            if i.sum()>40: C.append((x,tb[i],fb[i],sg*1.3,ex,4,1));used|=i
        for n_ in range(int((tb[0]-T0)/Pi)-1,int((tb[-1]-T0)/Pi)+2):
            c=T0+n_*Pi;i=(abs(tb-c)<.42)&~used
            if i.sum()>18 and (tb[i]<c-.08).sum()>4 and (tb[i]>c+.08).sum()>4: C.append((x,tb[i],fb[i],sg*1.2,ex,3,0))
    X=fitx.expo(json.load(open(f'lc/{ID}.json')));near=np.min(abs(X[:,0][:,None]-np.array(ev)),1)<9;ph=(X[:,0]-T0)-Pi*np.round((X[:,0]-T0)/Pi);X=X[(X[:,3]<2)&(near|(abs(ph)<.13))];return C,X
class Fit:
    def __init__(s,C,X):
        s.C=C;s.X=X;T=[];s.ix=[]
        for x,t,f,sg,ex,p,k in C: s.ix.append((sum(map(len,T)),len(t)));T.append(np.concatenate([t+a*ex for a in(-1/3,0,1/3)]))
        s.zi=sum(map(len,T));T.append(X[:,0]);T=np.concatenate(T);s.o=np.argsort(T,kind='stable');s.T=T[s.o];s.bad=None
    def model(s,v,T=None):
        o,TT=(s.o,s.T) if T is None else (np.arange(len(T)),T);p=path(v,TT);R=v[3:6];F=np.array([v[6],v[7],1-v[6]-v[7]]);L=np.empty(len(TT));L[o]=light(p,R,F);return L,p
    def res(s,v,full=False,only=None):
        mA,mB,mC,RA,RB,RC,fA,fB,qr,qg,dil=v[:11]
        if min(mA,mB,mC,RA,RB,RC,fA,fB,qr,qg)<=.005 or fA+fB>.8 or np.hypot(v[19],v[20])>.85 or np.hypot(v[13],v[14])>.5 or dil<-.3: return np.full(s.nr if hasattr(s,'nr') else 1,30.)
        p=path(v,s.T);L=np.empty(len(s.T));L[s.o]=light(p,v[3:6],np.array([fA,fB,1-fA-fB]));out=[];fu=[]
        for (x,t,f,sg,ex,pp,kd),(a,n) in zip(s.C,s.ix):
            m=(L[a:a+n]+L[a+n:a+2*n]+L[a+2*n:a+3*n])/3;m=(m+dil)/(1+dil);u=(t-t.mean())/np.ptp(t);A=m[:,None]*u[:,None]**np.arange(pp);w=np.ones(n)
            for _ in range(3): B=A*w[:,None];co=np.linalg.solve(B.T@B+1e-9*np.eye(pp),B.T@(f*w));r=(f-A@co)/sg;w=1/np.sqrt(1+r*r/9)
            out.append(np.sign(r)*np.sqrt(9*np.log1p(r*r/9)));fu.append((x,t,f,A@co,co,kd))
        Z=s.X;q=np.empty(len(s.T));P=np.empty_like(p);P[s.o]=p;P=P[s.zi:]
        mz=np.empty(len(Z))
        for fi,sc in((0,qg),(1,qr)):
            k=Z[:,3]==fi;mz[k]=-2.5*np.log10(np.maximum(light(P[k],v[3:6],np.array([fA*sc,fB*sc,1-(fA+fB)*sc])),1e-3))
        r=(Z[:,1]-mz)/np.hypot(Z[:,2],.02);out.append(np.sign(r)*np.sqrt(9*np.log1p(r*r/9)))
        M=mA+mB+mC;e=np.hypot(v[19],v[20]);a=(M*(v[17]/365.25)**2)**(1/3);fg=(fA+fB)*(qr*.6+qg*.2+.2);w=np.degrees(np.arctan2(v[20],v[19]))
        pr=[(a*((mA+mB)/M-fg)-.3630)/.012,(e-.3704)/.04,(mC-.72)/.06,(RC-.045*0-mC*.98)/.04,(RA-mA*.95-.03)/.05,(RB-mB*.95-.03)/.05,dil/.06,(qr-.65)/.2,(qg-.45)/.2,(v[21])/.0145,v[16]/.6,(fA/max(mA,.05)**2.8*mC**2.8/(1-fA-fB)-1)/.4,(fB/max(mB,.05)**2.8*mC**2.8/(1-fA-fB)-1)/.4]
        out.append(np.array(pr));r=np.concatenate(out);s.nr=len(r);return (r,fu,mz,pr) if full else r
SD=np.array([.05,.05,.05,.04,.04,.05,.02,.02,.1,.1,.03,.01,.03,.01,.01,.02,.08,.3,.5,.05,.05,.004])
if __name__=='__main__':
    C,X=load();F=Fit(C,X);print(len(C),'pieces',sum(len(c[1]) for c in C),'points, passages',[c[0] for c in C if c[6]],'ztf',len(X));v=np.array([.45,.45,.72,.45,.45,.72,.09,.09,.6,.45,.02,6.0531,60469.5624,0,0,0,0,227.6,60473.2,.3,-.2,.0]);F.res(v);t=time.time()
    for _ in range(10): r=F.res(v)
    print('time per model',(time.time()-t)/10,'cost',(r**2).sum(),len(r));p1=path(v,F.T,.05);p2=path(v,F.T,.02);print('step error (solar radii)',abs(p1-p2).max())
