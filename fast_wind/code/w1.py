# two epochs of the same quasar: divide, flatten, look for broad bands that changed. The forest cancels, a wind stays.
import os; os.environ['OPENBLAS_NUM_THREADS']='1'; os.environ['OMP_NUM_THREADS']='1'
import sys,glob,json,time,numpy as np
D=2.3e-4; L0=np.log(3600.); N=4380; NB=7; M=N//NB; LB=L0+(np.arange(M)*NB+NB/2-.5)*D; V=NB*D*299792.458; WID=(4,8,17,29); C_=299792.458
Z=np.load('list.npz'); S,DD,MM=Z['S'],Z['D'],Z['main']
LINES=((1020,1045),(1195,1260),(1380,1415),(1530,1565))      # the lines of the quasar itself change: not searched
def ratio(sf,sv,df,dv):
    w=np.where((sv>0)&(dv>0),1/(1/np.maximum(sv,1e-9)+1/np.maximum(dv,1e-9)),0); w=w[:M*NB].reshape(M,NB); s,d=sf[:M*NB].reshape(M,NB),df[:M*NB].reshape(M,NB); vs,vd=1/np.maximum(sv[:M*NB].reshape(M,NB),1e-9),1/np.maximum(dv[:M*NB].reshape(M,NB),1e-9)
    a,b=(w*d).sum(1),(w*s).sum(1); n=(w>0).sum(1); 
    with np.errstate(all='ignore'): R=a/b; E=np.sqrt((w*w*vd).sum(1)+R*R*(w*w*vs).sum(1))/abs(b)
    ok=(n>=5)&(b>0)&np.isfinite(R)&np.isfinite(E)&(E<.5*abs(R)); return np.where(ok,R,0),np.where(ok,E,1e9),ok,np.where(ok,b/np.maximum(w.sum(1),1e-30),0)
def flat(R,E,ok,z,cal=None):
    lr=LB-np.log(1+z); lam=np.exp(lr); use=ok&(lam>912)&(lam<1700)&(np.exp(LB)>3750)&(np.exp(LB)<9000)
    if cal is not None: R=R/cal; E=E/cal
    m=use.copy()
    for a,b in LINES: m&=~((lam>a)&(lam<b))
    if m.sum()<120: return None
    x=(lr-lr[use].mean())/(np.ptp(lr[use])/2); med=np.median(R[m]); 
    if med<=0: return None
    y=R/med; e=np.hypot(E/med,.03); w=np.where(m,1/e,0)
    for _ in range(12):
        P=np.polynomial.polynomial.polyvander(x,3); c,*_r=np.linalg.lstsq(P*w[:,None],y*w,rcond=None); f=P@c; u=(y-f)/e; sc=1.48*np.median(abs(u[m])); w=np.where(m,1/e*np.where(abs(u/sc)<2.0,1,2.0/np.maximum(abs(u/sc),1e-9))**1.0,0)
    if (f[use]<=.05).any(): return None
    return y/f-1,E/med/f,use,m,lam
def scan(q,e,use,m,lam):
    w=np.where(use,1/np.hypot(e,.03)**2,0); cw=np.r_[0,np.cumsum(w)]; cq=np.r_[0,np.cumsum(w*q)]; cn=np.r_[0,np.cumsum(use)]; ce=np.r_[0,np.cumsum(w*w*e*e)]; out=[]
    for n in WID:
        i=np.arange(0,M-n+1); a,b=i,i+n; s=max(n//2,6); l=np.maximum(a-s,0); r=np.minimum(b+s,M)
        W=cw[b]-cw[a]; g=(cn[b]-cn[a]>=.8*n)&(W>0); WL=cw[a]-cw[l]; WR=cw[r]-cw[b]; g&=(cn[a]-cn[l]>=.5*s)&(cn[r]-cn[b]>=.5*s)
        with np.errstate(all='ignore'): A=(cq[b]-cq[a])/W; BL=(cq[a]-cq[l])/WL; BR=(cq[r]-cq[b])/WR; st=np.sqrt(ce[b]-ce[a])/W
        X=A-(BL+BR)/2; edge=np.minimum(abs(A-BL),abs(A-BR))*np.sign(A)*((A-BL)*(A-BR)>0); c=np.exp((np.log(np.maximum(lam[a],1))+np.log(np.maximum(lam[b-1],1)))/2); g&=np.array([m[k:k+n].mean()>.7 for k in i])
        if g.sum()<30: continue
        mad=1.48*np.median(abs(X[g]-np.median(X[g]))); sg=np.hypot(np.maximum(mad,st),.012); out.append((n,i[g],X[g],edge[g],X[g]/sg[g],c[g],A[g]))
    return out
def best(o,k=6):
    L=[(abs(s),n,int(i),float(x),float(ed),float(s),float(c),float(a)) for n,I,X,ED,Sg,Cn,A in o for i,x,ed,s,c,a in zip(I,X,ED,Sg,Cn,A) if abs(x)>.12 and abs(s)>6 and abs(ed)>.08]; L.sort(reverse=True); K=[]
    for t in L:
        if all(t[2]+t[1]<=u[2] or t[2]>=u[2]+u[1] for u in K): K.append(t)
        if len(K)>=k: break
    return K
