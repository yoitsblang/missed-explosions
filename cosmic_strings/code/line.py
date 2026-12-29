# line search: for every twin pair as anchor, look for other twins on one line at right angles to its gap
import numpy as np,math,sys,time; from numba import njit,prange,set_num_threads
RR=np.array([.125,.25,.5,1.]); WW=np.array([3.,10.,30.,120.]); TOL=np.array([8.,8.,12.,18.]); CL=((.35,.8),(.55,1.3),(.9,2.1),(1.5,4.)); LG=np.array([math.lgamma(k+1) for k in range(20001)])
@njit(cache=True)
def lsf(k,mu,LG):              # -log10 P(>=k | mu)
    if k<=0: return 0.
    if k<=mu: return 0.
    t=-mu+k*math.log(mu)-LG[k]; s=1.; x=1.
    for i in range(1,200):
        x*=mu/(k+i); s+=x
        if x<1e-12*s: break
    return -(t+math.log(s))/math.log(10)
def cells(ra,dec):
    b=np.floor(dec+90).astype(np.int64); nr=np.maximum(1,np.floor(360*np.minimum(np.cos(np.radians(np.arange(180)-90.)),np.cos(np.radians(np.arange(180)-89.)))).astype(np.int64)); off=np.r_[0,np.cumsum(nr)]; c=off[b]+np.minimum((ra/360*nr[b]).astype(np.int64),nr[b]-1); o=np.argsort(c,kind='stable'); st=np.searchsorted(c[o],np.arange(off[-1]+1)); return o,st,nr,off
@njit(parallel=True,cache=True)
def scan(ra,dec,pa,st,nr,off,RR,WW,TOL,LG,I):
    N=len(I); out=np.zeros((N,len(RR)*len(WW),4)); R=RR[-1]; d2r=math.pi/180
    for ii in prange(N):
        i=I[ii]; U=np.empty(12000); V=np.empty(12000); Q=np.empty(12000); J=np.empty(12000,np.int64); n=0; b0=int(math.floor(dec[i]+90)); cnt=np.zeros(len(RR)); sd,cd=math.sin(dec[i]*d2r),math.cos(dec[i]*d2r)
        for b in range(max(0,b0-1),min(179,b0+1)+1):
            w=R/max(.02,math.cos(min(89.,abs(dec[i])+1)*d2r)); m=nr[b]; k0=int(math.floor((ra[i]-w)/360*m)); k1=int(math.floor((ra[i]+w)/360*m)); 
            if k1-k0>=m: k0=0;k1=m-1
            for kk in range(k0,k1+1):
                c=off[b]+(kk%m)
                for j in range(st[c],st[c+1]):
                    if j==i: continue
                    da=(ra[j]-ra[i]+540)%360-180; a=da*d2r; s1,c1=math.sin(dec[j]*d2r),math.cos(dec[j]*d2r); den=sd*s1+cd*c1*math.cos(a); x=c1*math.sin(a)/den/d2r; y=(cd*s1-sd*c1*math.cos(a))/den/d2r; r=math.hypot(x,y)
                    if r>R or n>=12000: continue
                    for q in range(len(RR)):
                        if r<=RR[q]: cnt[q]+=1
                    p=pa[j]-da*sd; z=(p-pa[i]+90)%180-90    # gap direction, turned into the anchor's frame
                    if abs(z)>2*TOL[-1]: continue
                    th=pa[i]*d2r; g=x*math.sin(th)+y*math.cos(th); l=x*math.cos(th)-y*math.sin(th)     # g along the gap, l along the line
                    if abs(g)>abs(l)*math.tan(TOL[-1]*d2r)+WW[-1]/3600: continue
                    U[n]=l; V[n]=g; Q[n]=z; J[n]=j; n+=1
        for q in range(len(RR)):
            rho=max(cnt[q],3.)/(math.pi*RR[q]**2)
            for w in range(len(WW)):
                W=WW[w]/3600; tol=TOL[w]; mu=rho*2*RR[q]*2*W*2*tol/180; nd=n if w<2 else 0; h=q*len(WW)+w; T=math.tan(tol*d2r)
                step=W/RR[q]; ns=0
                if nd==0: ns=int(math.ceil(T/step)); nd=2*ns+1
                for k in range(nd):
                    if w<2:
                        l=U[k]
                        if abs(l)>RR[q] or abs(l)<.004: continue
                        t=V[k]/l
                        if abs(t)>T: continue
                    else: t=(k-ns)*step
                    ang=math.atan(t)/d2r; c=0
                    for j in range(n):
                        if abs(U[j])<=RR[q] and abs(V[j]-t*U[j])<=W and abs(Q[j]+ang)<=tol: c+=1       # the gap must be at right angles to THIS line
                    if w<2: c-=1
                    v=lsf(c,mu,LG)
                    if v>out[ii,h,0]: out[ii,h,0]=v; out[ii,h,1]=c+1+(1 if w<2 else 0); out[ii,h,2]=mu; out[ii,h,3]=ang
    return out
def search(ra,dec,pa,I=None):
    o,st,nr,off=cells(ra,dec); inv=np.empty(len(o),np.int64); inv[o]=np.arange(len(o)); return scan(ra[o],dec[o],pa[o],st,nr,off,RR,WW,TOL,LG,inv if I is None else inv[I])

def clean(ra,dec,s):          # one twin per 5 arcsec; places with 6 or more twins within 1 arcmin are left out (big galaxies cut to pieces)
    from scipy.spatial import cKDTree
    r,d=np.radians(ra),np.radians(dec); X=np.c_[np.cos(d)*np.cos(r),np.cos(d)*np.sin(r),np.sin(d)]*206264.8; t=cKDTree(X); k=np.ones(len(ra),bool)
    for a,b in t.query_pairs(5.,output_type='ndarray'):
        if k[a] and k[b]: k[b]=False
    t=cKDTree(X[k]); n=np.array(t.query_ball_point(X[k],60.,return_length=True)); I=np.nonzero(k)[0]; k[I[n>=7]]=False; return k
