# third spectra: does N V do what C IV does? x=change in C IV, y=change in N V, epochs a (Sloan), c (third), b (DESI)
from cand import *; import sys
L=[it for it in json.load(open('blind.json')) if it['kind'] in('real','control') and it['p']==0]; 
import re; MK={}
for f in 'abc':
    for a,b in re.findall(r'(\d+):(\d)',open(f'marks_{f}.txt').read()): MK[int(a)]=int(b)
SP={}
for f in sorted(glob.glob('sp/*.npz')):
    z=np.load(f); ix=z['I']; need=[(k,int(i)) for k,i in enumerate(ix) if int(i) in {it['i'] for it in L}]
    if need:
        d={k:z[k] for k in ('sf','sv','df','dv')}
        for k,i in need: SP[i]=tuple(d[x][k].copy() for x in ('sf','sv','df','dv'))
E3=[]
for f in ['ep3.npz']+sorted(glob.glob('ep5*.npz')):
    z=np.load(f); E3+= [(int(k[0]),int(k[2]),z['f'][j],z['v'][j],f) for j,k in enumerate(z['k'])]
C=np.load('cal.npz')['C']
def box(q,e,u,a,n):
    s=max(n//2,6); b=a+n
    if a-s<0 or b+s>M: return None
    w=np.where(u,1/(e*e+.0009),0); 
    def m(i,j): 
        if u[i:j].sum()<.7*(j-i): return None
        return (w[i:j]*q[i:j]).sum()/w[i:j].sum()
    A,Lm,R=m(a,b),m(a-s,a),m(b,b+s)
    if None in (A,Lm,R): return None
    st=np.sqrt((w[a:b]**2*e[a:b]**2).sum())/w[a:b].sum(); return A-(Lm+R)/2,np.hypot(st,.02)
def pairlog(f1,v1,f2,v2,i):
    r=ratio(f1,v1,f2,v2); g=flat(*r[:3],DD['Z'][i])
    if g is None: return None
    q,e,u,m,lam=g; return prep(i,q.astype('f4'),np.where(u,e,9e9).astype('f4'),u,np.zeros(M))
out=[]; cache={}
for it in L:
    i=it['i']; n=int(WD[it['k']]); a=it['a']
    if i not in SP: continue
    sf,sv,df,dv=SP[i]; m0=S[i,4]
    for (j,mjd,f,v,src) in E3:
        if j!=i or abs(mjd-m0)<5: continue
        key=(i,mjd,src)
        if key not in cache: cache[key]=(pairlog(sf,sv,f,v,i),pairlog(f,v,df,dv,i),pairlog(sf,sv,df,dv,i))
        P=cache[key]
        if any(p is None for p in P): continue
        r=[]
        for p in P:
            X=box(p[0],p[1],p[2],a,n); Y=box(p[0],p[1],p[2],a+it['d'],n); r+= [X,Y]
        if any(x is None for x in r): continue
        out.append(dict(n=it['n'],i=i,kind=it['kind'],mark=MK[it['n']],q=it['q'],b=it['b'],mjd=mjd,m0=m0,r=[list(map(float,x)) for x in r]))
json.dump(out,open('third.json','w'))
def rep(sel,name):
    R=[o for o in out if sel(o)]
    if len(R)<4: print(name,len(R)); return
    x=np.array([o['r'][0][0] for o in R]);y=np.array([o['r'][1][0] for o in R]);ex=np.array([o['r'][0][1] for o in R]);ey=np.array([o['r'][1][1] for o in R]); X=np.array([o['r'][4][0] for o in R]);Y=np.array([o['r'][5][0] for o in R])
    xc=np.array([o['r'][2][0] for o in R]);yc=np.array([o['r'][3][0] for o in R])
    fx=x/X; fy=y/Y; g=(abs(X)>.08)&(abs(Y)>.08); mid=g&(fx>.25)&(fx<.75); out_=g&((fx<-.25)|(fx>1.25))
    from scipy.stats import spearmanr
    print(f"{name}: spectra {len(R)} quasars {len({o['i'] for o in R})} | slope y on x {np.sum(x*y/ey**2)/np.sum(x*x/ey**2):.2f} corr {np.corrcoef(x,y)[0,1]:.2f} spearman p {spearmanr(x,y)[1]:.1e} | fractions fx,fy (n {g.sum()}): corr {spearmanr(fx[g],fy[g])[0]:.2f} p {spearmanr(fx[g],fy[g])[1]:.1e}; median |fx-fy| {np.median(abs(fx-fy)[g]):.2f}; middle {mid.sum()} fy there {np.round(np.median(fy[mid]),2) if mid.sum() else None}; outside {out_.sum()}")
rep(lambda o:o['kind']=='real' and o['mark']==2,'sure real')
rep(lambda o:o['kind']=='real' and o['mark']==2 and o['q'],'sure real quiet')
rep(lambda o:o['kind']=='real' and o['mark']<2,'other real')
rep(lambda o:o['kind']=='control','wrong pairings')
# one value per quasar (mean over its extra visits is not used; the visit with the smallest error counts), and visits that lie between or outside the two known states
from scipy.stats import spearmanr
def perq(sel,name):
    B_={}
    for o in out:
        if sel(o):
            r=o['r']; 
            if abs(r[4][0])<.08 or abs(r[5][0])<.08: continue
            e=r[1][1]
            if o['n'] not in B_ or e<B_[o['n']][0]: B_[o['n']]=(e,r[0][0]/r[4][0],r[1][0]/r[5][0])
    v=np.array(list(B_.values())); 
    if len(v)<5: print(name,len(v)); return
    rho,p=spearmanr(v[:,1],v[:,2]); new=(v[:,1]>.25); print(f"{name}: one visit per wind n {len(v)} corr {rho:.2f} p {p:.1e} | carbon moved by more than half: {int((v[:,1]>.5).sum())}, nitrogen too {int(((v[:,1]>.5)&(v[:,2]>.5)).sum())} | carbon moved by less than half: {int((v[:,1]<=.5).sum())}, nitrogen too {int(((v[:,1]<=.5)&(v[:,2]<=.5)).sum())}")
perq(lambda o:o['kind']=='real' and o['mark']==2,'sure'); perq(lambda o:o['kind']=='real' and o['mark']<2,'not accepted'); perq(lambda o:o['kind']=='control','wrong pairings')
