# fetch a 200" Euclid field in four bands round a target, build the star shape from its own stars, keep a 16" stamp. usage: prep.py <list.json> <part> <parts>
import sys,json,os,time,re,numpy as np; sys.path.insert(0,'TOOLS/lens'); from s3cut import cut,fits,WCS; from concurrent.futures import ThreadPoolExecutor as T
from scipy import ndimage as nd; from scipy.optimize import least_squares
BN={'VIS':24.5,'Y':29.8,'J':30.1,'H':30.0}; OS=4; HW=22
def grid(): g=np.arange(-HW*OS-OS,HW*OS+OS+1)/OS; return g
def ev(E,dx,dy): return nd.map_coordinates(E,[(dy+HW+1)*OS,(dx+HW+1)*OS],order=3,mode='constant',prefilter=False)
def pre(E): return nd.spline_filter(E,order=3)
def epsf(im,sg,S,it=5):
    n=len(grid()); yy,xx=np.mgrid[0:n,0:n]; r=np.hypot(xx-n//2,yy-n//2)/OS; E=np.exp(-r**2/2/1.1**2)/(2*np.pi*1.1**2); P=[]
    for x,y in S:
        ix,iy=int(round(x)),int(round(y)); s=im[iy-HW:iy+HW+1,ix-HW:ix+HW+1]
        if s.shape==(2*HW+1,)*2 and np.isfinite(s).all(): P.append([ix,iy,x-ix,y-iy,s.astype(float)])
    if len(P)<3: return None
    Y,X=np.mgrid[-HW:HW+1,-HW:HW+1]; R=np.hypot(X,Y); core=R<6
    for k in range(it):
        F=pre(E); num=np.zeros((n,n)); den=np.zeros((n,n)); num2=np.zeros((n,n)); Q=[]
        for p in P:
            d=p[4]; b=np.median(d[R>19]); d=d-b
            def f(q): m=ev(F,X-q[0],Y-q[1])[core]; a=(m*d[core]).sum()/(m*m).sum(); return d[core]-a*m
            try: q=least_squares(f,[p[2],p[3]],diff_step=.01,max_nfev=12).x
            except Exception: continue
            m=ev(F,X-q[0],Y-q[1]); a=(m*d)[core].sum()/(m*m)[core].sum(); p[2],p[3]=q; rs=np.std((d-a*m)[core])/a; Q.append((rs,a,q,d,m,p))
        if len(Q)<3: return None
        md=np.median([q[0] for q in Q]); Q=[q for q in Q if q[0]<3*md+1e-9]
        for rs,a,q,d,m,p in Q:
            z=d/a-m; z=np.clip(z,-6*(sg/a+.05*m),6*(sg/a+.05*m)); w=1/((sg/a)**2+(.02*m)**2+1e-9)
            gx=np.round((X-q[0]+HW+1)*OS).astype(int).ravel(); gy=np.round((Y-q[1]+HW+1)*OS).astype(int).ravel(); ok=(gx>=0)&(gx<n)&(gy>=0)&(gy<n)
            np.add.at(num,(gy[ok],gx[ok]),(z*w).ravel()[ok]); np.add.at(den,(gy[ok],gx[ok]),w.ravel()[ok])
        c=lambda s:nd.gaussian_filter(num,s)/(nd.gaussian_filter(den,s)+1e-12)
        D=np.where(r<3,c(1.2),np.where(r<8,c(2.),c(4.))); E=E+D; E*=1/(E.sum()/OS**2)
    return pre(E),len(Q),md
def run(m):
    f=f"st/{m['id']}.npz"
    if os.path.exists(f): return 'have'
    K=[u for u in m['e'] if u.startswith('dr1/MER')]; tiles=sorted({u.split('/')[2] for u in K}); best=None; out={}
    ex=T(16)
    for t in tiles:
        try:
            k=[u for u in K if u.split('/')[2]==t and 'BGSUB-MOSAIC-VIS' in u][0]; im,h,s=cut(k,m['ra'],m['dec'],12,ex); g=(np.isfinite(im)&(im!=0)).mean()
            if im.shape[0]<100 or im.shape[1]<100: g*=.5
            if best is None or g>best[0]: best=(g,t)
        except Exception as e: pass
    if best is None or best[0]<.6: open('st/none.txt','a').write(f"{m['id']} no data {best}\n"); return 'empty'
    t=best[1]; S=None
    for b in BN:
        k=[u for u in K if u.split('/')[2]==t and (('BGSUB-MOSAIC-VIS' in u) if b=='VIS' else (f'BGSUB-MOSAIC-NIR-{b}' in u))]; kr=[u for u in K if u.split('/')[2]==t and (('MOSAIC-VIS-RMS' in u) if b=='VIS' else (f'MOSAIC-NIR-{b}-RMS' in u))]
        if not k or not kr: continue
        im,h,s=cut(k[0],m['ra'],m['dec'],200,ex); rm,h2,_=cut(kr[0],m['ra'],m['dec'],17,ex); w=WCS(h); x,y=w.all_world2pix([[m['ra'],m['dec']]],0)[0]; im=np.nan_to_num(im.astype("f4"))
        g=im[im!=0]; sg=1.4826*np.median(abs(g-np.median(g))) if len(g) else 0
        if sg==0: continue
        if S is None:       # choose stars in VIS once
            sm=nd.gaussian_filter(im,.8); pk=(sm==nd.maximum_filter(sm,9))&(sm>25*sg*.35); yy,xx=np.nonzero(pk); c=[]
            cs=lambda r:nd.convolve(im,(np.hypot(*np.mgrid[-r:r+1,-r:r+1])<=r+.3).astype(float))
            a2,a6,a18=cs(2),cs(6),cs(15)
            for X,Y in zip(xx,yy):
                if min(X,Y)<HW+2 or X>im.shape[1]-HW-3 or Y>im.shape[0]-HW-3 or np.hypot(X-x,Y-y)<70: continue
                F=a6[Y,X]; mag=24.5-2.5*np.log10(max(F,1e-9))
                if not 17.6<mag<22.6: continue
                n=((np.hypot(xx-X,yy-Y)<26)&(np.hypot(xx-X,yy-Y)>3)&(sm[yy,xx]>.03*sm[Y,X]+4*sg)).sum(); c.append((X,Y,mag,a2[Y,X]/F,a18[Y,X]/F,n,im[Y,X]/F))
            c=np.array(c)
            if len(c)<4: open('st/none.txt','a').write(f"{m['id']} few stars {len(c)}\n"); return 'few'
            q=c[c[:,5]==0]; v=np.sort(q[:,3]); 
            hi=np.percentile(v,97) if len(v)>5 else v.max(); lo=None
            hh,ed=np.histogram(q[:,3],bins=np.arange(.3,1.0,.02)); i=len(hh)-1-np.argmax(hh[::-1]*(ed[:-1][::-1]>.55)); pkc=ed[i]+.01     # the star ridge
            sel=q[(abs(q[:,3]-pkc)<.035)]; sel=sel[np.argsort(sel[:,2])][:40]; S=sel[:,:2]; out['nstar']=len(S); out['ridge']=pkc
        E=epsf(im,sg,S)
        if E is None: continue
        z=nd.uniform_filter(im,5); e=(abs(nd.gaussian_filter(im,4))<1.2*sg*.4)&(im!=0); cf=np.sqrt(max(1,25*np.var(np.clip(z[e],-4*sg,4*sg))/np.var(np.clip(im[e],-4*sg,4*sg)))) if e.sum()>2000 else 2.
        ix,iy=int(round(x)),int(round(y)); H=80; st=im[iy-H:iy+H+1,ix-H:ix+H+1]; w2=WCS(h2); x2,y2=w2.all_world2pix([[m['ra'],m['dec']]],0)[0]; jx,jy=int(round(x2)),int(round(y2)); rr=rm[jy-H:jy+H+1,jx-H:jx+H+1]
        if st.shape!=(161,161) or rr.shape!=(161,161): continue
        out[b]=st.astype('f4'); out[b+'_r']=rr.astype('f4'); out[b+'_E']=E[0].astype('f4'); out[b+'_i']=np.array([x-ix,y-iy,sg,cf,E[1],E[2]])
    np.savez_compressed(f,tile=t,**out); return f"{t} stars {out.get('nstar')} ridge {out.get('ridge',0):.2f} bands {[b for b in BN if b in out]} cf {[round(float(out[b+'_i'][3]),2) for b in BN if b in out]} psf-noise {[round(float(out[b+'_i'][5]),4) for b in BN if b in out]}"
if __name__=='__main__':
    L=json.load(open(sys.argv[1],encoding='utf8')); p,n=int(sys.argv[2]),int(sys.argv[3]); t0=time.time()
    for m in L[p::n]:
        try: r=run(m)
        except Exception as e: r='ERR '+repr(e)[:200]
        print(m['id'],m.get('name','')[:26],r,round(time.time()-t0),flush=True)
