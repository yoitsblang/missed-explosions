# final search: population noise, joint search C IV + N V and C IV + Si IV, single bands. used by run4.py, inj4.py
from w3 import *
PT=np.load('pop.npz'); db=NB*D; SH=dict(NV=round(np.log(LN['NV']/LN['CIV'])/db),SiIV=round(np.log(LN['SiIV']/LN['CIV'])/db)); CT=dict(NV=[-104,-109,-120,-126,-168,-175,-182,-189],SiIV=[-28,-34,-40,-45,-56,-80,-93,-107])
def beta(r): return (1-r*r)/(1+r*r)
def sigp(X,T,lam,k):
    n=WD[k]; j=np.arange(M); c=np.sqrt(lam*lam[np.minimum(j+n-1,M-1)]); s=np.full(M,np.nan)
    for f,g in ((0,c<1216),(1,c>=1216)):
        x,y=PT[f'{k}{f}'][:2]; t=T[k][g]; v=np.interp(t,x,y); v=np.where(t>x[-1],y[-1]*t/x[-1],v); s[g]=v
    s[~np.isfinite(T[k])]=np.nan; return s,c
def allsig(X,T,lam): return [sigp(X,T,lam,k) for k in range(4)]
def single(X,G,SG,m,mn=.12,sg=6.,ed=.08,top=8):
    L=[]; cm=np.r_[0,np.cumsum(m)]
    for k in range(4):
        n=WD[k]; s,c=SG[k]; x=np.nan_to_num(X[k]); gg=np.nan_to_num(G[k]); j=np.where((abs(x)>mn)&(abs(gg)>ed)&(abs(x)>sg*np.nan_to_num(s,nan=9)))[0]
        L+=[(abs(x[a])/s[a],k,a,x[a],gg[a],x[a]/s[a],c[a]) for a in j if (cm[a+n]-cm[a])>.7*n]
    L.sort(reverse=True); K=[]
    for t in L:
        if all(t[2]+WD[t[1]]<=v[2] or t[2]>=v[2]+WD[v[1]] for v in K): K.append(t)
        if len(K)>=top: break
    return K
@njit(cache=True)
def pr(X,SS,G,ok,d,M,mn):
    P=np.zeros(M); XN=np.zeros(M)
    for a in range(M):
        if not ok[a] or not np.isfinite(X[a]) or not np.isfinite(SS[a]): continue
        x=X[a]; sg=1. if x>0 else -1.; sc=abs(x)/SS[a]
        if abs(x)<mn or sc<3 or G[a]*sg<.5*mn: continue
        b=0.;bx=0.
        for j in range(a+d-1,a+d+2):
            if j<0 or j>=M or not np.isfinite(X[j]) or not np.isfinite(SS[j]): continue
            v=X[j]*sg/SS[j]
            if v>b and X[j]*sg>mn: b=v; bx=X[j]
        P[a]=min(sc,b); XN[a]=bx
    return P,XN
def joint(X,G,SG,m,d,top=3,mn=.05,lim=4.,ref='CIV',lo=.06,hi=.45):
    out=[]; cm=np.r_[0,np.cumsum(m)]; j=np.arange(M)
    for k in range(4):
        n=WD[k]; s,c=SG[k]; b=beta(c/LN[ref]); ok=(b>lo)&(b<hi)&((cm[np.minimum(j+n,M)]-cm[j])>.7*n); P,XN=pr(X[k],s,G[k],ok,d,M,mn)
        for a in np.argsort(-P)[:12]:
            if P[a]>=lim: out.append((P[a],k,a,X[k,a],X[k,a]/s[a],XN[a],b[a]))
    out.sort(reverse=True); K=[]
    for t in out:
        if all(abs(t[6]-u[6])>.012 for u in K): K.append(t)
    return K[:top]
def box(q,e,u,m,lam): X,G,T,_=scan1(q.astype('f8'),e.astype('f8'),u,m,WD); return X,G,T,allsig(X,T,lam)

def jmask(u,lam):      # for pairs of lines the Si IV emission line may stay: its own change has no partner in the forest
    m=u.copy()
    for a,b in ((1195,1262),(1530,1565),(1020,1045)): m&=~((lam>a)&(lam<b))
    return m
SH['GAP']=round(np.log(LN['NV']/LN['SiIV'])/db); CT['GAP']=[-28,-34,-40,-45,-56,-93,-107,-120]
SH['LINE']=SH['NV']; CT['LINE']=CT['NV']      # C IV on top of the Lyman alpha / N V emission lines (0.19-0.255c), partner N V in the forest
def pairs(X,G,SG,u,lam,d,p,top=3):
    if p==3: return joint(X,G,SG,u,d,top,lo=.19,hi=.256)
    m2=jmask(u,lam)
    return joint(X,G,SG,m2,d,top) if p<2 else joint(X,G,SG,m2,d,top,ref='SiIV',lo=.19,hi=.27)
