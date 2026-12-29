# two point sources, with and without a round galaxy; rivals: galaxy on A, galaxy on B, a third point. usage: fit.py <list.json> <part> <parts> <out.jsonl>
import sys,json,os,time,numpy as np; from scipy import ndimage as nd; from scipy.optimize import least_squares; from scipy.signal import fftconvolve
sys.path.insert(0,'TOOLS/lens'); from prep import ev,HW,OS,BN
B4=['VIS','Y','J','H']
def sers(X,Y,x,y,re,n=4.,sub=5):
    k=2*n-1/3; r=np.hypot(X-x,Y-y); I=np.exp(-k*((r/re)**(1/n)))
    iy,ix=np.nonzero(r<3); o=(np.arange(sub)-sub//2)/sub                       # finer near the centre
    for j,i in zip(iy,ix):
        a=X[j,i]-x+o[None,:]; b=Y[j,i]-y+o[:,None]; I[j,i]=np.exp(-k*((np.hypot(a,b)/re)**(1/n))).mean()
    return I/I.sum()
class Obj:
    def __init__(s,z,half):
        s.b=[b for b in B4 if b in z.files]; s.h=half; s.Y,s.X=np.mgrid[-half:half+1,-half:half+1]; c=80; s.d={}
        for b in s.b:
            x0,y0,sg,cf,n,md=z[b+'_i']; q=slice(c-half,c+half+1); D=z[b][q,q].astype(float); R=z[b+'_r'][q,q].astype(float); R=np.where((R>0)&np.isfinite(R)&(R<1e3*np.median(R)),R,1e9); E=z[b+'_E'].astype(float)
            k=np.arange(-HW,HW+1); K=ev(E,*np.meshgrid(k,k)); K=K/K.sum(); s.d[b]=[D,R,E,K,(D==0)|(R>=1e9)]
        s.cx,s.cy=x0,y0
    def pt(s,b,x,y): return ev(s.d[b][2],s.X-x,s.Y-y)
    def gal(s,b,x,y,re): return fftconvolve(sers(s.X,s.Y,x,y,re),s.d[b][3],mode='same')
    def lin(s,b,T,sys=None):
        D,R,_,_,bad=s.d[b]; w=1/np.sqrt(R**2+(sys if sys is not None else 0)); w=np.where(bad,0,w)
        A=np.stack([(t*w).ravel() for t in T]+[w.ravel()],1); y=(D*w).ravel(); f,*_=np.linalg.lstsq(A,y,rcond=None)
        for _ in range(3):
            n=[i for i in range(len(T)) if f[i]<0]
            if not n: break
            g=[i for i in range(A.shape[1]) if i not in n]; f=np.zeros(A.shape[1]); f[g]=np.linalg.lstsq(A[:,g],y,rcond=None)[0]
        C=np.linalg.pinv(A.T@A); return f,y-A@f,np.sqrt(np.diag(C))
    def sysn(s,F): s.sy={b:(.03*(F[b][0]))**2 for b in s.b}
    def solve(s,mode,p0,off,nfev=40,fixoff=False):
        off0=np.array(off,float)
        # p = A(2) B(2) [G(2) lnre]; off per band relative to the first band
        nb=len(s.b); q0=np.r_[p0,off0.ravel()] if not fixoff else np.array(p0,float)
        def parts(q):
            n=len(p0); o=q[n:].reshape(nb-1,2) if not fixoff else off0; o=np.vstack([[0,0],o]); return q[:n],o
        def comp(q):
            p,o=parts(q); T={}
            for i,b in enumerate(s.b):
                dx,dy=o[i]; t=[s.pt(b,p[0]+dx,p[1]+dy),s.pt(b,p[2]+dx,p[3]+dy)]
                if mode=='G': t.append(s.gal(b,p[4]+dx,p[5]+dy,np.exp(p[6])))
                if mode=='gA': t.append(s.gal(b,p[0]+dx,p[1]+dy,np.exp(p[4])))
                if mode=='gB': t.append(s.gal(b,p[2]+dx,p[3]+dy,np.exp(p[4])))
                if mode=='P': t.append(s.pt(b,p[4]+dx,p[5]+dy))
                T[b]=t
            return T
        def f(q):
            T=comp(q); r=np.concatenate([s.lin(b,T[b],s.sy[b])[1] for b in s.b]); p,o=parts(q); return np.r_[r,o.ravel()/.3]
        lo=np.full(len(q0),-np.inf); hi=np.full(len(q0),np.inf)
        if mode in('G',): lo[6],hi[6]=np.log(1.),np.log(25.); 
        if mode in('gA','gB'): lo[4],hi[4]=np.log(1.),np.log(25.)
        lo[:4]=np.array(p0[:4])-2.; hi[:4]=np.array(p0[:4])+2.; lo[len(p0):]=-1.5; hi[len(p0):]=1.5; q0=np.clip(q0,lo+1e-6,hi-1e-6)
        r=least_squares(f,q0,bounds=(lo,hi),diff_step=2e-3,x_scale=np.r_[np.ones(len(p0)),np.full(len(q0)-len(p0),.3)],max_nfev=nfev); T=comp(r.x); p,o=parts(r.x); c={}; F={}; e={}
        for b in s.b: fl,rs,er=s.lin(b,T[b],s.sy[b]); c[b]=float((rs**2).sum()); F[b]=fl; e[b]=er
        return dict(p=p,off=o[1:],chi=c,tot=sum(c.values()),F=F,e=e,T=T)
def img(o,b,m): return o.d[b][0]-sum(f*t for f,t in zip(m['F'][b][:2],m['T'][b][:2]))-m['F'][b][-1]
def points(o,sep,m):
    # sharp points in visible light near the catalogue place: height over the light just around them
    b=o.b[0]; D=np.where(o.d[b][4],0,o.d[b][0]); sg=np.median(o.d[b][1]); h=nd.gaussian_filter(D,.7)-nd.gaussian_filter(D,2.2); h=h/nd.gaussian_filter(D*0+sg,1); R=np.hypot(o.X,o.Y); T=o.pt(b,0.,0.); k=(nd.gaussian_filter(T,.7)-nd.gaussian_filter(T,2.2)).max()
    pk=(h==nd.maximum_filter(h,5))&(h>4)&(R<47); I=np.argsort(-h[pk])[:9]; Q=[(float(x),float(y),float(v*sg/k)) for x,y,v in zip(o.X[pk][I],o.Y[pk][I],h[pk][I])]; best=None
    for a in range(len(Q)):
        for c in range(a+1,len(Q)):
            d=.1*np.hypot(Q[a][0]-Q[c][0],Q[a][1]-Q[c][1])
            if d<.35 or d>5.5: continue
            v=min(Q[a][2],Q[c][2]); w=np.log(v)+.5*np.log(max(Q[a][2],Q[c][2]))-(8*abs(np.log(d/sep)) if sep else 0)-.12*np.hypot((Q[a][0]+Q[c][0])/2,(Q[a][1]+Q[c][1])/2)/10*1.5
            if best is None or w>best[0]: best=(w,Q[a],Q[c])
    return best,Q
def fit(z,sep=None):
    o=Obj(z,62); best,Q=points(o,sep,None)
    if best is None: raise RuntimeError('fewer than two sharp points')
    A,B=np.array(best[1][:2]),np.array(best[2][:2]); mid=(A+B)/2; s=np.hypot(*(B-A)); r=s/2+10; h=int(np.ceil(r+max(abs(mid))))+1; h=min(h,70); c=o.h; o=Obj(z,h); m=np.hypot(o.X-mid[0],o.Y-mid[1])>r
    for b in o.b: o.d[b][4]=o.d[b][4]|m
    off=np.zeros((len(o.b)-1,2)); ap={b:0 for b in o.b}; o.sy={b:0 for b in o.b}
    p=np.r_[A,B]
    for k in range(3):
        q=o.solve('2',p,off,12); p,off=q['p'],q['off']; o.sy={b:(.03*(q['F'][b][0]*q['T'][b][0]+q['F'][b][1]*q['T'][b][1]))**2 for b in o.b}
    m2=q; ref='H' if 'H' in o.b else o.b[-1]; L=nd.gaussian_filter(np.where(o.d[ref][4],0,img(o,ref,m2)),1.5); L[np.hypot(o.X-mid[0],o.Y-mid[1])>r-3]=-1; j=np.argmax(L); st=[A+(B-A)*f for f in(.3,.5,.75)]+[np.array([o.X.flat[j],o.Y.flat[j]],float)]
    G=[o.solve('G',np.r_[p,g,np.log(5.)],off,9,True) for g in st]; G.sort(key=lambda m:m['tot']); g=o.solve('G',G[0]['p'],off,25,True); g=o.solve('G',g['p'],off,12)
    if len(G)>1 and np.hypot(*(G[1]['p'][4:6]-g['p'][4:6]))>1.5: g2=o.solve('G',G[1]['p'],off,25,True); g=g if g['tot']<g2['tot'] else o.solve('G',g2['p'],off,12)
    b=o.b[0]
    if g['F'][b][1]>g['F'][b][0]: pp=g['p'].copy(); pp[:2],pp[2:4]=g['p'][2:4],g['p'][:2]; g=o.solve('G',pp,g['off'],8)
    out={'G':g}; q=[m2,o.solve('2',g['p'][:4],g['off'],15)]; out['m2']=min(q,key=lambda m:m['tot'])
    for k in('gA','gB'): out[k]=o.solve(k,np.r_[g['p'][:4],np.log(5.)],g['off'],25)
    out['P']=o.solve('P',g['p'][:6],g['off'],25); return o,out
def summ(o,m):
    g=m['G']; A,B,Gp=g['p'][:2],g['p'][2:4],g['p'][4:6]; d=B-A; s=np.hypot(*d); u=d/s; al=float((Gp-A)@u/s); ac=float(((Gp-A)[0]*u[1]-(Gp-A)[1]*u[0])/s)
    zp={b:BN[b] for b in o.b}; mg=lambda b,f: None if f<=0 else round(zp[b]-2.5*np.log10(f),2)
    r=dict(sep=round(s*.1,3),along=round(al,3),across=round(ac,3),re=round(float(np.exp(g['p'][6]))*.1,2),A=[float(round(v,2)) for v in A],B=[float(round(v,2)) for v in B],Gp=[float(round(v,2)) for v in Gp],bands={})
    for b in o.b:
        n=(~o.d[b][4]).sum();  r['bands'][b]=dict(A=mg(b,g['F'][b][0]),B=mg(b,g['F'][b][1]),G=mg(b,g['F'][b][2]),snG=round(float(g['F'][b][2]/g['e'][b][2]),1),d2=round(m['m2']['chi'][b]-g['chi'][b],1),dA=round(m['gA']['chi'][b]-g['chi'][b],1),dB=round(m['gB']['chi'][b]-g['chi'][b],1),dP=round(m['P']['chi'][b]-g['chi'][b],1),c2=round(g['chi'][b]/n,2),A2=mg(b,m['m2']['F'][b][0]),B2=mg(b,m['m2']['F'][b][1]))
    return r
if __name__=='__main__':
    L=json.load(open(sys.argv[1],encoding='utf8')); p,n=int(sys.argv[2]),int(sys.argv[3]); out=sys.argv[4]; have={json.loads(l)['id'] for l in open(out)} if os.path.exists(out) else set(); t0=time.time()
    for m in L[p::n]:
        f=f"st/{m['id']}.npz"
        if m['id'] in have or not os.path.exists(f): continue
        try:
            o,q=fit(np.load(f),float(m['sep']) if m.get('sep') else None); r=dict(id=m['id'],**summ(o,q))
            np.savez_compressed(f"st/{m['id']}_m.npz",**{f'{b}_{k}':v.astype('f4') for b in o.b for k,v in dict(d=o.d[b][0]-q['G']['F'][b][-1],a=q['G']['F'][b][0]*q['G']['T'][b][0],b=q['G']['F'][b][1]*q['G']['T'][b][1],g=q['G']['F'][b][2]*q['G']['T'][b][2],r=o.d[b][1]).items()})
        except Exception as e: r=dict(id=m['id'],err=repr(e)[:200])
        open(out,'a').write(json.dumps(r)+'\n'); print(m['id'],round(time.time()-t0),{k:v for k,v in r.items() if k!='bands'},flush=True)
