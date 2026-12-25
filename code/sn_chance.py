# chance photos: difference of a photo taken during the event and one from another year (Dark Energy Camera chips).  chance.py <seconds> [ids..] -> chance.json, exp/<id>_<filter>_<year>.png
import sys,json,re,os,time,math,urllib.request,csv; sys.path[:0]=['F:/Clusters/nova/sn']; import noir,fz,numpy as np; from scipy import ndimage as nd; from PIL import Image
P='F:/Clusters/nova/sn/'; D=P+'exp/'; W=420
def page(i,a,d):
    p=D+i+'.html'
    if not os.path.exists(p):
        time.sleep(4); s=urllib.request.urlopen(urllib.request.Request(f'https://www.legacysurvey.org/viewer/exposures/?ra={a:.5f}&dec={d:.5f}&layer=ls-dr10&size=60',headers={'User-Agent':'research script'}),timeout=60).read(); open(p,'wb').write(s)
    s=open(p,encoding='utf8').read(); return [dict(f=m[1],e=int(m[2]),c=m[3],t=float(m[4]),x=int(m[5]),y=int(m[6]),file=m[7].split('/')[-1],h=int(m[8]),yr=2000+(float(m[9])-51544.5)/365.25) for m in re.finditer(r'>decam (\w+) (\d+) (\w+)</a>, ([\d.]+) sec \(x,y ~ (-?\d+),(-?\d+)\).*?\((decam/\S+) \[(\d+)\]\).*?= MJD ([\d.]+)\)',s,re.S)]
def sky2pix(h,ra,dec):
    a0,d0=math.radians(h['CRVAL1']),math.radians(h['CRVAL2']); a,d=math.radians(ra),math.radians(dec); c=math.sin(d0)*math.sin(d)+math.cos(d0)*math.cos(d)*math.cos(a-a0); X=math.degrees(math.cos(d)*math.sin(a-a0)/c); Y=math.degrees((math.cos(d0)*math.sin(d)-math.sin(d0)*math.cos(d)*math.cos(a-a0))/c)
    pv=lambda k,n:float(h.get(f'PV{k}_{n}',1. if n==1 else 0.))
    def f(x,y):
        r=math.hypot(x,y); A=[1,x,y,r,x*x,x*y,y*y,x**3,x*x*y,x*y*y,y**3]; B=[1,y,x,r,y*y,x*y,x*x,y**3,y*y*x,y*x*x,x**3]; return sum(pv(1,n)*A[n] for n in range(11)),sum(pv(2,n)*B[n] for n in range(11))
    x,y=X,Y
    for _ in range(12): u,v=f(x,y); x+=X-u; y+=Y-v
    M=np.array([[h['CD1_1'],h['CD1_2']],[h['CD2_1'],h['CD2_2']]]); q=np.linalg.solve(M,[x,y]); return q[0]+h['CRPIX1']-1,q[1]+h['CRPIX2']-1
def cut(q,md,ra,dec):
    p=noir.chip(md,q['h']); b,L=fz.hdus(p); h=L[-1][0]; x,y=sky2pix(h,ra,dec); y0=int(round(y))-W; A,_=fz.rows(p,len(L)-1,y0,y0+2*W+1); x0=int(round(x))-W; O=np.full((2*W+1,2*W+1),np.nan); a,b_=max(0,x0),min(A.shape[1],x0+2*W+1); O[:,a-x0:b_-x0]=A[:,a:b_]; g=nd.median_filter(np.nan_to_num(O[::8,::8],nan=np.nanmedian(O)),25); bg=np.nanmedian(O); return O-bg,x-x0,y-y0,h['CRVAL1'],0
def stars(I):
    J=np.nan_to_num(I); J=J-nd.zoom(nd.median_filter(J[::6,::6],15),(J.shape[0]/len(J[::6]),J.shape[1]/len(J[0,::6])),order=1)[:J.shape[0],:J.shape[1]]; s=1.48*np.median(abs(J)); G=nd.gaussian_filter(J,1.5); m=(G==nd.maximum_filter(G,9))&(G>4*s)&(I<30000); yy,xx=np.nonzero(m); S=[]
    for y,x in zip(yy,xx):
        if min(y,x)<12 or max(y,x)>2*W-12: continue
        c=J[y-7:y+8,x-7:x+8]; 
        if not np.isfinite(I[y-7:y+8,x-7:x+8]).all(): continue
        Y,X=np.mgrid[-7:8,-7:8]; w=np.exp(-(X*X+Y*Y)/12.); t=(c*w).sum()
        if t<=0: continue
        cx,cy=(c*w*X).sum()/t*1.5,(c*w*Y).sum()/t*1.5; fl=c[np.hypot(X,Y)<7].sum(); v=((c*w*(X*X+Y*Y)).sum()/t)
        S.append((x+cx,y+cy,fl,v,c.max()))
    return np.array(S)
def diff(A,B,pa,pb,rot=0.):
    # bring B onto A: matched stars -> affine + flux ratio + blur
    a,b=stars(A),stars(B); dx,dy=pa[0]-pb[0],pa[1]-pb[1]; M=[]
    if len(a)<3 or len(b)<3: raise ValueError(f'few stars {len(a)} {len(b)}')
    a1=a[np.argsort(-a[:,2])][:150]; b1=b[np.argsort(-b[:,2])][:150]; best=None
    for th in sorted(set([0.]+[t*g for g in(1,-1) for t in(rot,)]),key=abs):
        c,s_=math.cos(th),math.sin(th); r_=lambda q:(pa[0]+c*(q[:,0]-pb[0])-s_*(q[:,1]-pb[1]),pa[1]+s_*(q[:,0]-pb[0])+c*(q[:,1]-pb[1])); u,v=r_(b1); ex=(a1[:,None,0]-u[None]).ravel(); ey=(a1[:,None,1]-v[None]).ravel(); g=(abs(ex)<30)&(abs(ey)<30); ex,ey=ex[g],ey[g]
        if not len(ex): continue
        cnt=((abs(ex[:,None]-ex[None])<2)&(abs(ey[:,None]-ey[None])<2)).sum(1); k=cnt.argmax()
        if best is None or cnt[k]>best[0]: w=(abs(ex-ex[k])<2)&(abs(ey-ey[k])<2); best=(int(cnt[k]),th,float(np.median(ex[w])),float(np.median(ey[w])),r_)
    vote,th,sx,sy,_=best; c,s_=math.cos(th),math.sin(th); bu=pa[0]+c*(b[:,0]-pb[0])-s_*(b[:,1]-pb[1])+sx; bv=pa[1]+s_*(b[:,0]-pb[0])+c*(b[:,1]-pb[1])+sy
    for s in a:
        r=np.hypot(bu-s[0],bv-s[1]); k=r.argmin()
        if r[k]<3: M.append((*s,*b[k]))
    M=np.array(M); g=(M[:,4]<25000)&(M[:,9]<25000)&(M[:,2]>0)&(M[:,7]>0); M=M[g]; M=M[np.argsort(-M[:,2])][:120]
    for _ in range(3):
        X=np.c_[np.ones(len(M)),M[:,0]-W,M[:,1]-W]; cx=np.linalg.lstsq(X,M[:,5],rcond=None)[0]; cy=np.linalg.lstsq(X,M[:,6],rcond=None)[0]; r=np.hypot(X@cx-M[:,5],X@cy-M[:,6]); lr=np.log(M[:,2]/M[:,7]); k=(r<max(.5,3*np.median(r)))&(abs(lr-np.median(lr))<.3); M=M[k]
    yy,xx=np.mgrid[0:2*W+1,0:2*W+1]; q=cx[0]+cx[1]*(xx-W)+cx[2]*(yy-W),cy[0]+cy[1]*(xx-W)+cy[2]*(yy-W); bad=nd.map_coordinates((~np.isfinite(B)).astype(float),[q[1],q[0]],order=1,cval=1)>.01; R=nd.map_coordinates(np.nan_to_num(B),[q[1],q[0]],order=3); ra=float(np.exp(np.median(np.log(M[:,2]/M[:,7])))); va,vb=np.median(M[:,3]),np.median(M[:,8])
    A2=np.nan_to_num(A); ba=~np.isfinite(A); best=None; pts=[(int(round(m[0])),int(round(m[1]))) for m in M[:40]]
    for s in np.arange(-2.4,2.41,.2):
        U=nd.gaussian_filter(A2,-s) if s<0 else A2; V=nd.gaussian_filter(R,s) if s>0 else R; e=np.median([np.abs((U-ra*V)[y-5:y+6,x-5:x+6]).sum()/max(1,m[2]) for (x,y),m in zip(pts,M)])
        if best is None or e<best[0]: best=(e,s,U,V)
    e,s,U,V=best; Z=U-ra*V; Z[nd.binary_dilation(ba|bad,iterations=3)]=np.nan; Z-=nd.zoom(nd.median_filter(np.nan_to_num(Z[::6,::6]),21),(Z.shape[0]/len(Z[::6]),Z.shape[1]/len(Z[0,::6])),order=1)[:Z.shape[0],:Z.shape[1]]; return Z,U,ra*V,dict(n=len(M),sh=[round(sx,1),round(sy,1)],vote=vote,rot=round(math.degrees(th),2),shift=float(np.median(np.hypot(X@cx-0,0))*0+np.median(r)),ratio=ra,blur=float(s),resid=float(e)),M
def phot(Z,x,y,r=5):
    yy,xx=np.mgrid[0:Z.shape[0],0:Z.shape[1]]; return float(np.nansum(Z[np.hypot(xx-x,yy-y)<r]))
def measure(Z,x,y,M):
    rng=np.random.default_rng(1); f=phot(Z,x,y); L=[]
    for _ in range(400):
        u,v=rng.uniform(20,2*W-20,2)
        if np.hypot(u-x,v-y)<15 or not np.isfinite(Z[int(v)-6:int(v)+7,int(u)-6:int(u)+7]).all(): continue
        L.append(np.nansum(Z[int(v)-5:int(v)+6,int(u)-5:int(u)+6]*(np.hypot(*np.mgrid[-5:6,-5:6])<5)))
    s=1.48*np.median(np.abs(L-np.median(L))); c=np.nan_to_num(Z[int(round(y))-6:int(round(y))+7,int(round(x))-6:int(round(x))+7]); c=nd.gaussian_filter(c,1.2); k=np.unravel_index(c.argmax(),c.shape); return f,s,(k[1]-6+round(x)-x,k[0]-6+round(y)-y)
