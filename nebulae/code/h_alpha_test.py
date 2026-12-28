import urllib.request,urllib.parse,json,sys,os,numpy as np; from astropy.io import fits; from concurrent.futures import ThreadPoolExecutor
P='F:/Clusters/nova/pn/sha/'; W=900; PX=.4
def g(n,h,a,d):
    f=P+n+'.fits'
    if os.path.exists(f): return f
    u='https://alasky.cds.unistra.fr/hips-image-services/hips2fits?'+urllib.parse.urlencode(dict(hips=h,width=W,height=W,fov=W*PX/3600,projection='TAN',coordsys='icrs',ra=a,dec=d,format='fits'))
    b=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research script'}),timeout=100).read(); open(f,'wb').write(b); return f
yy,xx=np.mgrid[0:W,0:W]
def box(I,k):   # mean filter
    c=np.cumsum(np.cumsum(np.pad(I,((k+1,k),(k+1,k)),mode='edge'),0),1); n=2*k+1; return (c[n:,n:]-c[:-n,n:]-c[n:,:-n]+c[:-n,:-n])/n**2
def run(n,a,d,rad=6.5,inner=1.8):
    S=np.squeeze(fits.getdata(g(n+'_sha','CDS/P/SHS',a,d))).astype(float); R=np.squeeze(fits.getdata(g(n+'_r','CDS/P/DECaPS/DR2/r',a,d))).astype(float)
    NM=inner<0
    if np.isfinite(S).mean()<.8 or np.isfinite(R).mean()<.8: print(n,'not covered'); return
    S=np.nan_to_num(S,nan=np.nanmedian(S)); R=np.nan_to_num(R,nan=np.nanmedian(R)); S-=np.median(S); R-=np.median(R); sS=1.48*np.median(abs(S)); sR=1.48*np.median(abs(R))
    Rb=box(R,2); sb=1.48*np.median(abs(Rb-np.median(Rb))); c=W/2-.5; r0=np.hypot(xx-c,yy-c)*PX
    # stars: local peaks of the smoothed r picture, sharp
    pk=(Rb>12*sb); m=np.zeros_like(pk); 
    core=(R>25*sR); 
    for _ in range(1): pass
    mk=box(core.astype(float),6)>.004; mk[(r0<rad+1)]=False   # mask: 6 pixels around bright cores, never inside the spot
    inn=r0<rad; mid=inn&(R>8*sR); mk|=(box(mid.astype(float),2)>.02)&inn&(r0<rad); mk|=(r0<inner)
    if inner<0: mk[r0<rad]=False; inner=0   # controls only: measure the whole object, core included
    def spot(I,x,y,own=True):
        x0,x1,y0,y1=int(x-60),int(x+61),int(y-60),int(y+61); q=np.hypot(xx[y0:y1,x0:x1]-x,yy[y0:y1,x0:x1]-y)*PX; M=mk[y0:y1,x0:x1]; J=I[y0:y1,x0:x1]; k=(q<rad)&~M&(q>=inner); b=(q>12)&(q<20)&~M
        if k.sum()<.5*(q<rad).sum() or b.sum()<300: return None
        return (np.mean(J[k]) if NM else np.mean(np.clip(J[k],None,np.median(J[k])+6*(sS if I is S else sR))))-np.median(J[b])
    vS,vR=spot(S,c,c),spot(R,c,c)
    if vS is None: print(n,'too crowded'); return
    rng=np.random.default_rng(3); Q=[]; nt=0
    while len(Q)<300 and nt<4000:
        nt+=1; x,y=rng.uniform(70,W-70,2)
        if np.hypot(x-c,y-c)*PX<30: continue
        u=spot(S,x,y); v=spot(R,x,y)
        if u is not None: Q.append((u,v))
    if len(Q)<60: print(n,'too crowded for random places',len(Q)); return
    Q=np.array(Q); e=1.48*np.median(abs(Q-np.median(Q,0)),0); vS-=np.median(Q[:,0]); vR-=np.median(Q[:,1])
    # field stars: aperture 3.2", isolated, medium bright
    L=[]; ys,xs=np.nonzero((Rb==np.maximum.reduce([np.roll(np.roll(Rb,i,0),j,1) for i in range(-3,4) for j in range(-3,4)]))&(Rb>40*sb)&(Rb<800*sb)); 
    for x,y in zip(xs,ys):
        if min(x,y)<30 or max(x,y)>W-30: continue
        q=np.hypot(xx[y-20:y+21,x-20:x+21]-x,yy[y-20:y+21,x-20:x+21]-y)*PX; A=S[y-20:y+21,x-20:x+21]; B=R[y-20:y+21,x-20:x+21]; fs=A[q<3.2].sum()-np.median(A[(q>5)&(q<7.5)])*(q<3.2).sum(); fr=B[q<3.2].sum()-np.median(B[(q>5)&(q<7.5)])*(q<3.2).sum()
        if fr>0 and fs>0: L.append((fr,fs))
    L=np.array(L); k=np.median(L[:,1]/L[:,0]); fa=L[L[:,0]<np.median(L[:,0])]; kf=np.median(fa[:,1]/fa[:,0]); k=min(k,kf) if False else kf
    E=(vS/vR)/k if vR>0 else np.inf; rr=np.random.default_rng(1).normal; b=(vS+e[0]*rr(size=20000))/np.maximum(vR+e[1]*rr(size=20000),1e-9)/k; lo,hi=np.percentile(b,[2.3,97.7])
    o=dict(n=n,sha=round(vS/e[0],1),r=round(vR/e[1],1),E=round(float(E),2),lo=round(float(lo),2),hi=round(float(hi),2),stars=len(L),gas=bool(vS/e[0]>5 and E>3 and lo>1.5)); print(o,flush=True); return o
if __name__=='__main__':
    T=json.load(open(P+'targets.json')); O=[]
    for t in T:
        if len(sys.argv)>1 and t[0] not in sys.argv[1:]: continue
        try: O.append((t,run(t[0],t[1],t[2],*(t[3:5]))))
        except Exception as x: print(t[0],repr(x)[:120],flush=True)
    json.dump(O,open(P+(sys.argv[1]+'.json' if 0 else 'sha1.json'),'w'))
