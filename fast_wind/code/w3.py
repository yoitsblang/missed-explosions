# stage B: calibration, box search and first sorting of every band that changed. w3.py -> hits.npy, cal.npz
from w1 import *; import time; from numba import njit
LN=dict(CIV=1549.06,SiIV=1396.76,NV=1240.15,Lya=1215.67,CIII=1175.7,PV=1121.0,SIV=1070.0,OVI=1033.8,NIII=990.5,CIIIa=977.0); NAM=list(LN); LV=np.array([LN[n] for n in NAM]); WD=np.array(WID)
def sets(files=None):
    I=[];Q=[];E_=[];U=[];B=[]
    for f in files or sorted(glob.glob('q/*.npz')):
        z=np.load(f); I.append(z['I']);Q.append(z['q']);E_.append(z['e']);U.append(z['u']);B.append(z['b'])
    return [np.concatenate(x) for x in (I,Q,E_,U,B)]
def calib(I,Q,U):
    old=S[I,4]<55000; C=np.zeros((2,M),'f4')      # old Sloan camera and BOSS camera have their own errors
    for g in (0,1):
        s=old==(g==0)
        for j in range(M):
            v=np.log1p(np.maximum(Q[s,j][U[s,j]],-.97))
            if len(v)>=40: C[g,j]=np.median(v)
    return C,np.where(old,0,1)
@njit(cache=True)
def scan1(q,e,u,m,WD):
    M=len(q); w=np.zeros(M); 
    for j in range(M): w[j]=1/(e[j]*e[j]+.0009) if u[j] else 0.
    cw=np.zeros(M+1);cq=np.zeros(M+1);cn=np.zeros(M+1);cm=np.zeros(M+1);ce=np.zeros(M+1)
    for j in range(M): cw[j+1]=cw[j]+w[j];cq[j+1]=cq[j]+w[j]*q[j];cn[j+1]=cn[j]+u[j];cm[j+1]=cm[j]+m[j];ce[j+1]=ce[j]+(w[j]*w[j]*e[j]*e[j] if u[j] else 0.)
    X=np.full((len(WD),M),np.nan);G=X.copy();T=X.copy();A_=X.copy()
    for k in range(len(WD)):
        n=WD[k]; s=max(n//2,6)
        for a in range(0,M-n+1):
            b=a+n; l=max(a-s,0); r=min(b+s,M)
            if cn[b]-cn[a]<.8*n or cn[a]-cn[l]<.5*s or cn[r]-cn[b]<.5*s: continue
            W=cw[b]-cw[a]; A=(cq[b]-cq[a])/W; L=(cq[a]-cq[l])/(cw[a]-cw[l]); R=(cq[r]-cq[b])/(cw[r]-cw[b]); X[k,a]=A-(L+R)/2; T[k,a]=np.sqrt(ce[b]-ce[a])/W; A_[k,a]=A
            G[k,a]=min(abs(A-L),abs(A-R))*np.sign(A) if (A-L)*(A-R)>0 else 0.
    return X,G,T,A_
def refit(L,e,m,lr,it=8):          # cubic through the logarithm of the ratio, robust; exactly the same if old and new are exchanged
    k=np.where(m)[0]; x=lr[k]; x0,xs=x.mean(),np.ptp(x)/2; P=np.vander((x-x0)/xs,4); y=L[k]; s=np.hypot(e[k],.03); w=1/s
    for _ in range(it):
        A=P*w[:,None]; c=np.linalg.solve(A.T@A+1e-9*np.eye(4),A.T@(y*w)); d=(y-P@c)/s; sc=1.48*np.median(abs(d)); r=abs(d)/max(sc,1e-6); w=np.where(r<2,1,2/np.maximum(r,1e-9))/s
    return L-np.vander((lr-x0)/xs,4)@c
def prep(i,q,e,u,cal):
    lr=LB-np.log(1+DD['Z'][i]); lam=np.exp(lr); u=u&(q>-.97); m=u.copy()
    for a,b in LINES: m&=~((lam>a)&(lam<b))
    R=np.where(u,1+q,1.); L=np.where(u,np.log(R)-cal,0.); el=np.where(u,e/R,9e9)
    return np.where(u,refit(L,el,m,lr),0.),el,u,m,lam
def sig(X,T,lam,k):
    n=WD[k]; j=np.arange(M); c=np.sqrt(lam*lam[np.minimum(j+n-1,M-1)]); s=np.full(M,np.nan); x=X[k]
    for f in (c<1216,c>=1216):
        g=f&np.isfinite(x)
        if g.sum()>20: s[g]=np.hypot(np.maximum(1.48*np.median(abs(x[g]-np.median(x[g]))),T[k][g]),.012)
    return s,c
def look(q,e,u,m,lam,k6=8,mn=.12,sg=6.,ed=.08):
    X,G,T,A=scan1(q.astype('f8'),e.astype('f8'),u,m,WD); SG=[sig(X,T,lam,k) for k in range(4)]; L=[]; cm=np.r_[0,np.cumsum(m)]
    for k in range(4):
        n=WD[k]; s,c=SG[k]; ok=np.isfinite(X[k])&np.isfinite(s); j=np.where(ok&(abs(np.nan_to_num(X[k]))>mn)&(abs(np.nan_to_num(G[k]))>ed)&(abs(np.nan_to_num(X[k]))>sg*np.nan_to_num(s,nan=9)))[0]
        for a in j:
            if (cm[a+n]-cm[a])>.7*n: L.append((abs(X[k,a])/s[a],k,a,X[k,a],G[k,a],X[k,a]/s[a],c[a]))
    L.sort(reverse=True); K=[]
    for t in L:
        n=WD[t[1]]
        if all(t[2]+n<=v[2] or t[2]>=v[2]+WD[v[1]] for v in K): K.append(t)
        if len(K)>=k6: break
    return K,X,SG
def comp(t,X,SG,lam):
    """change at the place where every other line would sit if this band is line x: returns matrix [x][y]=(change, sigma)"""
    k=t[1]; n=WD[k]; s,c=SG[k]; Rm=np.full((len(LV),len(LV),2),np.nan)
    for x in range(len(LV)):
        r=t[6]/LV[x]
        if r>1.01: continue
        for y in range(len(LV)):
            if y==x: continue
            j=np.nanargmin(abs(np.where(np.isfinite(c),c,9e9)-LV[y]*r))
            if abs(c[j]/(LV[y]*r)-1)>.002: continue
            best=None
            for jj in range(max(j-1,0),min(j+2,M)):
                if np.isfinite(X[k,jj]) and np.isfinite(s[jj]) and (best is None or X[k,jj]*np.sign(t[3])/s[jj]>best[1]): best=(X[k,jj]*np.sign(t[3]),X[k,jj]*np.sign(t[3])/s[jj])
            if best: Rm[x,y]=best
    return Rm
if __name__=='__main__':
    t0=time.time(); I,Q,E_,U,B=sets(); C,g=calib(I,Q,U); np.savez('cal.npz',C=C); H=[];RM=[]
    for n,i in enumerate(I):
        q,e,u,m,lam=prep(i,Q[n],E_[n],U[n],C[g[n]]); K,X,SG=look(q,e,u,m,lam)
        for t in K: H.append((i,DD['Z'][i],S[i,7],S[i,6],*t)); RM.append(comp(t,X,SG,lam))
    H=np.array(H); RM=np.array(RM); np.savez('hits.npz',H=H,R=RM); print(len(I),'pairs',len(H),'bands in',len(set(H[:,0])),'quasars',round(time.time()-t0),'s')
    print('calibration max',np.abs(C).max(1).round(3)); lam=H[:,10]; print('bands bluer than 1216:',(lam<1216).sum(),' between 1260 and 1380:',((lam>1260)&(lam<1380)).sum(),' redder',(lam>1415).sum())
