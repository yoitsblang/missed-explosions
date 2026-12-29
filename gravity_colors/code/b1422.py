import numpy as np,sys
from scipy.optimize import least_squares
from sie import alpha,M
N=['A','B','C','D']
R=np.array([[.38925,.31998],[0,0],[-.33388,-.74771],[.95065,-.80215]])   # Patnaik 1999, 8.4 GHz VLBA
# 1/20 of image size along elongation (their own error estimate): A 2.1mas@53, B 2.5@43, C 1.6@16, D .9@123
size=[(2.11,.37,53),(2.52,.28,43),(1.57,.45,16),(.89,.59,123)]
F=np.array([152,164,81,5.])
A0=np.array([216.15882306857105,22.933581110308314])
def load():
    import json,math
    G=json.load(open('g4.json'))['B1422+231']; o=[]
    g=sorted(G,key=lambda x:float(x['phot_g_mean_mag'])); g=[g[0],g[1],g[2],g[3]]
    b=g[1]; cd=math.cos(math.radians(float(b['dec'])))
    return [((float(x['ra'])-float(b['ra']))*3600*cd,(float(x['dec'])-float(b['dec']))*3600,float(x['ra_error']),float(x['dec_error']),float(x['ra_dec_corr'] or 0)) for x in g]
O=load()
G0=np.array([.742,-.656]); 
def res(p,sig=2e-4,sl=.01,ferr=.1):
    q=p[:7]; b=p[7:9]; r=[]
    mu=[]
    for (x,y),f in zip(R,F):
        ax,ay=alpha(q,x,y); m=M(q,x,y)
        d=np.array([x-ax-b[0],y-ay-b[1]]); d=m@d
        r+=list(d/sig); mu.append(abs(np.linalg.det(m)))
    mu=np.array(mu); s=np.sum(F*mu/(ferr*F)**2)/np.sum((mu/(ferr*F))**2)
    r+=list((F-s*mu)/(ferr*F)); r+=list((q[5:7]-G0)/sl); r+=[(np.hypot(q[1],q[2])-.15)/.15]
    return np.array(r)
def fit(seed):
    rng=np.random.default_rng(seed); best=None
    p0=np.array([.78,*rng.normal(0,.2,2),*rng.normal(0,.15,2),*G0,*(R.mean(0)*0+[.4,-.4]+rng.normal(0,.1,2))])
    try: s=least_squares(res,p0,x_scale=[.1,.1,.1,.1,.1,.01,.01,.1,.1],max_nfev=3000); return s
    except Exception: return None
if __name__=='__main__':
    S=[fit(i) for i in range(40)]; S=[s for s in S if s is not None]; S.sort(key=lambda s:s.cost)
    print([round(2*s.cost,2) for s in S[:8]]); p=S[0].x; np.save('b1422_p.npy',p)
    print('b e1 e2 g1 g2 xg yg',np.round(p[:7],4),'src',np.round(p[7:],4))
    Ms=[M(p,*r) for r in R]; print('mu',[round(np.linalg.det(m),2) for m in Ms])
    al=[np.array(alpha(p,*r)) for r in R]
    # data: optical - radio, relative to B, mas
    D=np.array([[(O[i][0]-R[i][0])*1e3,(O[i][1]-R[i][1])*1e3] for i in range(4)]); print('Gaia-radio rel. B',D.round(2).tolist())
    def cov(i):
        a,b,pa=size[i]; t=np.radians(pa); e=np.array([np.sin(t),np.cos(t)]); n=np.array([np.cos(t),-np.sin(t)])
        C=(a/20)**2*np.outer(e,e)+(b/20)**2*np.outer(n,n)+.02**2*np.eye(2)
        o=O[i]; return C+np.array([[o[2]**2,o[2]*o[3]*o[4]],[o[2]*o[3]*o[4],o[3]**2]])
    def solve(p,use=(0,2,3),withk=True,extra=0.):
        Ms=[M(p,*r) for r in R]; al=[np.array(alpha(p,*r)) for r in R]
        J=[];Y=[]
        for i in use:
            J.append(np.c_[Ms[i]-Ms[1],(Ms[i]@al[i]-Ms[1]@al[1])*1e3]); Y.append(D[i]-D[1])
        J=np.concatenate(J);Y=np.concatenate(Y); n=len(use); C=np.zeros((2*n,2*n))
        for a,i in enumerate(use):
            for b,j in enumerate(use): C[2*a:2*a+2,2*b:2*b+2]=cov(1)+extra**2*np.eye(2)+(cov(i)+extra**2*np.eye(2) if i==j else 0)
        if not withk: J=J[:,:2]
        W=np.linalg.inv(C); H=np.linalg.inv(J.T@W@J); x=H@J.T@W@Y; r=Y-J@x; return x,np.sqrt(np.diag(H)),r@W@r,r
    for use in ((0,2),(0,2,3)):
        for wk in (False,True):
            for ex in (0,.3):
                x,e,c,r=solve(p,use,wk,ex); print('images',use,'extra',ex,'s=(%.3f,%.3f)+-(%.3f,%.3f) mas'%(x[0],x[1],e[0],e[1]),('k=%.2e+-%.1e'%(x[2],e[2]) if wk else ''),'chi2 %.1f'%c,'rest',r.round(2).tolist())
