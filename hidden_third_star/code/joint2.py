# joint orbit with Gaia's single positions. joint2.py <use times><old><gaia> <steps>
import json,sys,numpy as np
from ltte_core import M,S,T00,P00,old,yr
from gast import t as gt,psi,BL,w as gw,e as ge
from scipy.optimize import least_squares
AU=499.0048/60; W=1/np.hypot(ge,.03); Q,_=np.linalg.qr(BL*W[:,None]); proj=lambda y: y*W-Q@(Q.T@(y*W)); Y0=proj(gw); SI,CO=np.sin(psi),np.cos(psi); PLX=1.8457
tN=[M[:,1],S[:,1]]; ob=np.r_[M[:,2],S[:,2]]; er=np.hypot(np.r_[M[:,3],S[:,3]],2e-4); n1=len(M)
oN=np.array([round((yr(y)-T00)/P00) for y,h,s in old]); oT=np.array([T00+N*P00+h/24 for N,(y,h,s) in zip(oN,old)]); oE=np.array([s/24 for y,h,s in old])
def anom(t,e,P3,tau):
    m=2*np.pi*(t-tau)/P3; m=np.mod(m+np.pi,2*np.pi)-np.pi; u=m+e*np.sin(m)
    for _ in range(12): u-=(u-e*np.sin(u)-m)/(1-e*np.cos(u))
    n=2*np.arctan2(np.sqrt(1+e)*np.sin(u/2),np.sqrt(1-e)*np.cos(u/2)); return n,(1-e*e)/(1+e*np.cos(n))
def split(p): T0,dP,ph,lA,ec,es,lP3,tau,ci,Om,fl=p; return T0,P00+dP,ph,np.exp(lA)/1440,np.hypot(ec,es),np.arctan2(es,ec),np.exp(lP3)*365.25,tau,ci,Om,fl
def parts(p,use):
    T0,P,ph,A,e,w,P3,tau,ci,Om,fl=split(p)
    if e>.9 or abs(ci)>.995 or not 2<P3/365.25<200 or not .3<A*1440<300 or not .6<fl<1.02: return None
    z=lambda t:(lambda n,r:A*(r*np.sin(n+w)+e*np.sin(w)))(*anom(t,e,P3,tau)); o=[]
    if use[0]: t=T0+np.r_[M[:,1],S[:,1]+ph]*P; o.append((ob-t-z(t))/er)
    if use[1]: t=T0+oN*P; o.append((oT-t-z(t))/oE)
    if use[2]:
        n,r=anom(gt,e,P3,tau); a=A*1440/AU/np.sqrt(1-ci*ci)*PLX*fl; th=n+w; x=a*r*(np.cos(th)*np.cos(Om)-np.sin(th)*np.sin(Om)*ci); y=a*r*(np.cos(th)*np.sin(Om)+np.sin(th)*np.cos(Om)*ci); o.append(Y0-proj(y*SI+x*CO))
    return np.concatenate(o)
def lnp(p,use):
    q=parts(p,use); return -1e30 if q is None else -.5*(q@q)-.5*((p[4]**2+p[5]**2)/.16)-.5*((p[10]-.92)/.05)**2
if __name__=='__main__':
    use=[int(c) for c in sys.argv[1]]; ns=int(sys.argv[2]); rng=np.random.default_rng(11); G=[]; nr=sum(k*n for k,n in zip(use,(len(ob),len(oN),len(gt))))
    for _ in range(80):
        e0=rng.uniform(0,.5); w0=rng.uniform(-np.pi,np.pi); P3=np.exp(rng.uniform(np.log(6),np.log(40)))
        p=np.array([T00+rng.normal(0,.003),8.3e-5+rng.normal(0,1e-5),.4645,np.log(rng.uniform(5,25)),e0*np.cos(w0),e0*np.sin(w0),np.log(P3),59000+rng.uniform(0,1)*P3*365.25,rng.uniform(-.8,.8),rng.uniform(0,2*np.pi),.92])
        f=lambda q:(lambda z: np.full(nr+3,1e2) if z is None else np.r_[z,q[4]/.4,q[5]/.4,(q[10]-.92)/.05])(parts(q,use))
        try: s=least_squares(f,p,x_scale=[1e-3,1e-5,1e-4,.2,.1,.1,.2,300,.2,.5,.05],max_nfev=120); G.append((lnp(s.x,use),s.x,s.jac))
        except Exception: pass
    G.sort(key=lambda g:-g[0]); 
    for l,x,_ in G[:3]+[g for g in G if g[0]<G[0][0]-3][:3]: print('   chi2 %.1f of %d  P3 %.2f yr A %.2f min e %.3f w %.0f i %.1f dP %.3e'%(-2*l,nr,np.exp(x[6]),np.exp(x[3]),np.hypot(x[4],x[5]),np.degrees(np.arctan2(x[5],x[4])),np.degrees(np.arccos(x[8])),x[1]))
    x0,J=G[0][1],G[0][2]; C0=np.linalg.pinv(J.T@J); L0=np.linalg.cholesky(C0+np.diag(np.diag(C0))*1e-6+1e-18*np.eye(11)); nw=44
    w=np.array([x0+.7*L0@rng.normal(0,1,11) for _ in range(nw)]); L=np.array([lnp(x,use) for x in w]); w[L<-1e20]=x0; L=np.array([lnp(x,use) for x in w]); C=[]; acc=0
    for it in range(ns):
        for i in range(nw):
            a,b=rng.choice(nw,2,replace=False); g=1. if it%10==0 else 2.38/np.sqrt(22)*rng.uniform(.4,1.1); x=w[i]+g*(w[a]-w[b])+.02*L0@rng.normal(0,1,11); l=lnp(x,use)
            if np.log(rng.random())<l-L[i]: w[i],L[i]=x,l; acc+=1
        if it>ns//3 and it%5==0: C.append(np.c_[w,L])
    C=np.vstack(C); np.save(f'j2_{sys.argv[1]}.npy',C); P3=np.exp(C[:,6]); A=np.exp(C[:,3]); e=np.hypot(C[:,4],C[:,5]); inc=np.degrees(np.arccos(C[:,8])); Mi=1.061+.80; f=(A/AU)**3/P3**2; si=np.sin(np.radians(inc)); m3=np.full(len(f),.5)
    for _ in range(200): m3=(f*(Mi+m3)**2)**(1/3)/si
    print('acceptance %.2f'%(acc/ns/nw)); pr=lambda n,v: print('  %-20s %.6g  (68%%: %.6g to %.6g; 95%%: %.6g to %.6g)'%(n,*np.percentile(v,[50,16,84,2.5,97.5])))
    for n,v in(('P3 years',P3),('swing minutes',A),('e',e),('inclination',inc),('m3 suns',m3),('P pair days',P00+C[:,1]),('light share',C[:,10]),('ln post',C[:,-1])): pr(n,v)
