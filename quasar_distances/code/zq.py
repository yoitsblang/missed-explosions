# quasar redshift from a SPHEREx spectrum: smooth continuum (spline) + broad emission lines with free, non-negative strengths. zq.py <name> [true z]
import sys,json,numpy as np; from scipy.optimize import nnls; from scipy.interpolate import BSpline
R={'D1':41,'D2':41,'D3':41,'D4':35,'D5':112,'D6':128}
LN=[('CIV',[(.1549,1)]),('CIII]',[(.1909,1)]),('MgII',[(.2799,1)]),('Hg',[(.4341,1)]),('Hb+OIII',[(.4862,1),(.4960,.33),(.5008,1)]),('Ha',[(.6565,1)]),('HeI+Pg',[(1.0833,1),(1.0941,.35)]),('Pb',[(1.2822,1)]),('Pa',[(1.8756,1)])]
def load(n):
    L=json.load(open(f'spx/{n}.json')); L=[l for l in L if .74<l[0]<5.01 and np.isfinite(l[1]) and l[2]>0]; l=np.array([x[:3] for x in L]); r=np.array([R[x[3]] for x in L]); b=np.array([x[3] for x in L]); return l[:,0],l[:,1],l[:,2],r,b
def cont(x,K=9):
    u=(np.log(x)-np.log(.74))/(np.log(5.02)-np.log(.74)); t=np.r_[[0]*3,np.linspace(0,1,K-2),[1]*3]; return BSpline.design_matrix(np.clip(u,0,1-1e-9),t,3).toarray()
def lines(x,r,z,fw=5000.):
    out=[];nm=[]
    for n,c in LN:
        t=0
        for l0,a in c: m=l0*(1+z); s=m*np.hypot(1/r,fw/299792.)/2.355; t=t+a*np.exp(-.5*((x-m)/s)**2)
        if ((abs(x-c[0][0]*(1+z))<x/r)).sum()>=2: out.append(t); nm.append(n)
    return np.array(out).T.reshape(len(x),-1),nm
def clean(x,f,e,r):      # version 2: a point goes only if it stands far from at least 3 neighbours of (nearly) the same colour; a real line lifts them all
    k=np.ones(len(x),bool)
    for i in range(len(x)):
        n=(abs(x/x[i]-1)<.35/r[i]); n[i]=False
        if n.sum()>=3: m=np.median(f[n]); s=max(1.4826*np.median(abs(f[n]-m)),np.median(e[n]),e[i]); k[i]=abs(f[i]-m)<5*s
    B=cont(x,14); q=[]; o=np.argsort(x); d=(f[o][1:]-f[o][:-1])/np.hypot(e[o][1:],e[o][:-1]); near=(x[o][1:]/x[o][:-1]-1)<.25/r[o][1:]; s=1.4826*np.median(abs(d[near])) if near.sum()>30 else 1.
    return k,max(s,1)
def fit(x,f,e,r,z,B):
    T,nm=lines(x,r,z); A=np.hstack([B,-B,T])/e[:,None]; c,rn=nnls(A,f/e,maxiter=5000); return rn**2,c[2*B.shape[1]:],nm,c
def scan(x,f,e,r,ZG=None):
    ZG=np.exp(np.arange(np.log(1.2),np.log(5.2),.0025))-1 if ZG is None else ZG; B=cont(x); P=np.linalg.pinv(B/e[:,None]); c0=(((f/e)-(B/e[:,None])@(P@(f/e)))**2).sum()
    # fast: project the continuum out, then nnls on the lines only
    Q,_=np.linalg.qr(B/e[:,None]); y=f/e; y=y-Q@(Q.T@y); out=[]
    for z in ZG:
        T,nm=lines(x,r,z); 
        if T.shape[1]==0: out.append(c0); continue
        T=T/e[:,None]; T=T-Q@(Q.T@T); c,rn=nnls(T,y,maxiter=2000); out.append(rn**2)
    return ZG,np.array(out),c0
if __name__=='__main__':
    for a in sys.argv[1:]:
        n,_,tz=a.partition('='); x,f,e,r,b=load(n); k,s=clean(x,f,e,r); x,f,e,r=x[k],f[k],e[k]*s,r[k]; Z,C,c0=scan(x,f,e,r); sc=max(1,C.min()/(len(x)-20)); D=(c0-C)/sc; i=D.argmax(); far=abs(np.log((1+Z)/(1+Z[i])))>.03; j=np.where(far,D,-1).argmax(); in1=Z[D>D[i]-1]
        T,nm=lines(x,r,Z[i]); Q,_=np.linalg.qr(cont(x)/e[:,None]); T=T/e[:,None]; T=T-Q@(Q.T@T); y=f/e; y=y-Q@(Q.T@y); c,_=nnls(T,y); er=np.sqrt(np.diag(np.linalg.pinv(T.T@T)))*sc**.5
        print(f"{n}: points {len(x)} (left out {(~k).sum()}, errors x{s:.2f}) best z {Z[i]:.3f} ({in1.min():.3f}-{in1.max():.3f}) better than no lines by {D[i]:.1f}, next best z {Z[j]:.2f} with {D[j]:.1f} {'| true '+tz if tz else ''} | "+', '.join('%s %.1f'%(m,v/q) for m,v,q in zip(nm,c,er)))
