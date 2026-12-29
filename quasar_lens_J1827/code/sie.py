# 1) two points + elliptical Sersic galaxy in VIS,Y,J,H   2) lens model: elliptical isothermal galaxy + outer pull; which images and brightnesses follow?
import sys,json,numpy as np; from fit import *; from scipy.optimize import least_squares,minimize
def esers(o,x,y,re,q,pa,n,sub=5):
    c,s=np.cos(pa),np.sin(pa); k=2*n-1/3
    def I(X,Y): u=(X-x)*c+(Y-y)*s; v=-(X-x)*s+(Y-y)*c; return np.exp(-k*((np.sqrt(q*u*u+v*v/q)/re)**(1/n)))
    M=I(o.X,o.Y); iy,ix=np.nonzero(np.hypot(o.X-x,o.Y-y)<4); g=(np.arange(sub)-sub//2)/sub
    for j,i in zip(iy,ix): M[j,i]=I(o.X[j,i]+g[None,:],o.Y[j,i]+g[:,None]).mean()
    return M/M.sum()
def galfit(nm):
    z=np.load(f'st/{nm}.npz'); r=[json.loads(l) for f in('of0.jsonl','of1.jsonl','of2.jsonl') for l in open(f) if f'"{nm}"' in l][0]; A,B,G=map(np.array,(r['A'],r['B'],r['Gp'])); o=Obj(z,34); 
    mid=(A+B)/2; 
    for b in o.b: o.d[b][4]=o.d[b][4]|(np.hypot(o.X-mid[0],o.Y-mid[1])>30)
    o.sy={b:(.03*(10**(-.4*(r['bands'][b]['A']-BN[b]))*o.pt(b,*A)))**2 for b in o.b}; nb=len(o.b)
    def comp(p):
        T={}
        for i,b in enumerate(o.b): dx,dy=(0,0) if i==0 else p[10+2*i-2:12+2*i-2]; T[b]=[o.pt(b,p[0]+dx,p[1]+dy),o.pt(b,p[2]+dx,p[3]+dy),fftconvolve(esers(o,p[4]+dx,p[5]+dy,np.exp(p[6]),p[7],p[8],p[9]),o.d[b][3],mode='same')]
        return T
    def f(p): T=comp(p); return np.concatenate([o.lin(b,T[b],o.sy[b])[1] for b in o.b]+[p[10:]/.3])
    best=None
    for pa in (0.3,1.1,1.9,2.7):
        p0=np.r_[A,B,G,np.log(r['re']*10),.8,pa,3.,np.zeros(2*nb-2)]; lo=np.r_[A-2,B-2,G-4,np.log(1.),.25,-1.,.6,np.full(2*nb-2,-1.5)]; hi=np.r_[A+2,B+2,G+4,np.log(40.),1.,4.2,6.,np.full(2*nb-2,1.5)]
        s=least_squares(f,np.clip(p0,lo+1e-4,hi-1e-4),bounds=(lo,hi),diff_step=3e-3,x_scale=np.r_[np.ones(6),.3,.2,.5,1.,np.full(2*nb-2,.3)],max_nfev=40)
        if best is None or s.cost<best.cost: best=s
        print('  start pa',pa,'chi2',round(2*s.cost,1),'q %.2f pa %.0f n %.1f re %.2f"'%(s.x[7],np.degrees(s.x[8])%180,s.x[9],np.exp(s.x[6])*.1),flush=True)
    p=best.x; T=comp(p); print('A',p[:2].round(2),'B',p[2:4].round(2),'G',p[4:6].round(2)); mags={}
    for b in o.b: fl,_,er=o.lin(b,T[b],o.sy[b]); mags[b]=[round(float(BN[b]-2.5*np.log10(v)),2) for v in fl[:3]]
    print(mags); return p,mags
def defl(x,y,b,q,ph,g1,g2):       # isothermal ellipsoid (Kormann 1994) + shear; lens at 0,0
    c,s=np.cos(ph),np.sin(ph); u=x*c+y*s; v=-x*s+y*c; f=np.sqrt(1-q*q)+1e-9; psi=np.sqrt(q*q*u*u+v*v)+1e-9; au=b*np.sqrt(q)/f*np.arctan(f*u/psi); av=b*np.sqrt(q)/f*np.arctanh(np.clip(f*v/psi,-.999999,.999999)); return au*c-av*s+g1*x+g2*y,au*s+av*c+g2*x-g1*y
def mag(x,y,P):
    h=1e-4; a=lambda X,Y:np.array(defl(X,Y,*P)); dx=(a(x+h,y)-a(x-h,y))/2/h; dy=(a(x,y+h)-a(x,y-h))/2/h; return 1/((1-dx[0])*(1-dy[1])-dx[1]*dy[0])
def images(bx,by,P,R=1.6,n=321):
    g=np.linspace(-R,R,n); X,Y=np.meshgrid(g,g); ax,ay=defl(X,Y,*P); D=np.hypot(X-ax-bx,Y-ay-by); out=[]
    for j,i in zip(*np.nonzero((D==__import__('scipy.ndimage',fromlist=['x']).minimum_filter(D,5))&(D<.12))):
        s=least_squares(lambda t:[t[0]-defl(t[0],t[1],*P)[0]-bx,t[1]-defl(t[0],t[1],*P)[1]-by],[X[j,i],Y[j,i]]); 
        if s.cost<1e-12 and all(np.hypot(s.x[0]-o[0],s.x[1]-o[1])>.02 for o in out): m=mag(*s.x,P); out.append((round(float(s.x[0]),3),round(float(s.x[1]),3),round(float(m),2)))
    return sorted(out,key=lambda o:-abs(o[2]))
def lens(A,B,G,q0,pa0,ratio,shear):
    a,b=(A-G)*.1,(B-G)*.1; best=None; rng=np.random.default_rng(3)
    def f(p):
        P=(p[0],p[1],p[2],p[3],p[4]) if shear else (p[0],p[1],p[2],0,0); s=lambda t:np.array(t)-np.array(defl(t[0],t[1],*P)); d=(s(a)-s(b))/.01; m=np.log(abs(mag(*a,P)/mag(*b,P))/ratio)/.2; pr=[(p[1]-q0)/.15,np.sin(p[2]-pa0)/.25*(1-min(p[1],.99))*3]+([p[3]/.07,p[4]/.07] if shear else []); return np.r_[d,m,pr]
    for _ in range(60):
        p0=[rng.uniform(.3,.7),rng.uniform(.4,.95),rng.uniform(0,np.pi)]+([rng.normal(0,.05),rng.normal(0,.05)] if shear else []); 
        try: s=least_squares(f,p0,bounds=([.1,.3,-1]+([-.3,-.3] if shear else []),[1.5,.995,4.2]+([.3,.3] if shear else [])))
        except Exception: continue
        if best is None or s.cost<best.cost: best=s
    p=best.x; P=(p[0],p[1],p[2],*(p[3:5] if shear else (0,0))); s=np.mean([np.array(t)-np.array(defl(t[0],t[1],*P)) for t in(a,b)],0); return p,2*best.cost,f(p),images(s[0],s[1],P)
if __name__=='__main__':
    nm=sys.argv[1]; p,m=galfit(nm); A,B,G=p[:2],p[2:4],p[4:6]; print('distance A-G %.3f" B-G %.3f" A-B %.3f" angle %.0f'%(np.hypot(*(A-G))*.1,np.hypot(*(B-G))*.1,np.hypot(*(A-B))*.1,np.degrees(np.arccos((A-G)@(B-G)/np.hypot(*(A-G))/np.hypot(*(B-G)))))); pa=p[8] if p[7]<1 else 0
    # the long side of the light: u axis has weight q (longer), so position angle = pa
    ra=10**(.4*(m['VIS'][1]-m['VIS'][0])); print('light ratio A/B',round(ra,2))
    for sh in(False,True):
        q,c,r,I=lens(A,B,G,p[7],p[8],ra,sh); print('shear' if sh else 'no shear','ring %.3f" q %.2f (light %.2f) pa %.0f (light %.0f)'%(q[0],q[1],p[7],np.degrees(q[2])%180,np.degrees(p[8])%180),'g',q[3:].round(3),'chi2 %.1f'%c,'terms',r.round(1)); print('   images x,y,magnification:',I,'| A',((A-G)*.1).round(3),'B',((B-G)*.1).round(3))
