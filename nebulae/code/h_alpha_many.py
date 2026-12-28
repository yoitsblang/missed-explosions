# quick hydrogen test for many spots: small pictures (5', 0.8"/px) of H-alpha film (SHS) and DECaPS2 r. sha2.py <seconds> -> sha2.json (resumable)
import urllib.request,urllib.parse,json,sys,os,io,time,numpy as np; from astropy.io import fits; from concurrent.futures import ThreadPoolExecutor
W=376; PX=.8; yy,xx=np.mgrid[0:W,0:W]; c=W/2-.5; F='sha2.json'; O=json.load(open(F)) if os.path.exists(F) else {}
def get(h,a,d):
    u='https://alasky.cds.unistra.fr/hips-image-services/hips2fits?'+urllib.parse.urlencode(dict(hips=h,width=W,height=W,fov=W*PX/3600,projection='TAN',coordsys='icrs',ra=a,dec=d,format='fits'))
    for k in range(3):
        try: return np.squeeze(fits.getdata(io.BytesIO(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research script'}),timeout=60).read()))).astype(float)
        except Exception as e: er=e; time.sleep(2+3*k)
    raise er
def box(I,k): q=np.cumsum(np.cumsum(np.pad(I,((k+1,k),(k+1,k)),mode='edge'),0),1); n=2*k+1; return (q[n:,n:]-q[:-n,n:]-q[n:,:-n]+q[:-n,:-n])/n**2
def meas(S,R,rad):
    if np.isfinite(S).mean()<.8 or np.isfinite(R).mean()<.8 or np.nanstd(S)==0: return dict(err='not covered')
    S=np.nan_to_num(S,nan=np.nanmedian(S)); R=np.nan_to_num(R,nan=np.nanmedian(R)); S=S-np.median(S); R=R-np.median(R); sR=1.48*np.median(abs(R)); sS=1.48*np.median(abs(S)); core=R>15*sR; mk=box(core.astype(float),3)>.015; r0=np.hypot(xx-c,yy-c)*PX; near=r0<rad; mk[near]=(box(core.astype(float),1)>.05)[near]
    bigS=box(S,2)
    def spot(I,x,y,s):
        h=int((rad+17)/PX)+1; x,y=int(round(x)),int(round(y)); q=np.hypot(xx[y-h:y+h+1,x-h:x+h+1]-x,yy[y-h:y+h+1,x-h:x+h+1]-y)*PX; M=mk[y-h:y+h+1,x-h:x+h+1]; J=I[y-h:y+h+1,x-h:x+h+1]; k=(q<rad)&~M; b=(q>rad+4)&(q<rad+16)&~M
        if k.sum()<.4*(q<rad).sum() or b.sum()<150: return None
        return np.mean(np.clip(J[k],None,np.median(J[k])+6*s))-np.median(J[b])
    vS,vR=spot(S,c,c,sS),spot(R,c,c,sR)
    if vS is None: return dict(err='crowded')
    rng=np.random.default_rng(3); Q=[]; h=int((rad+17)/PX)+3
    for _ in range(900):
        x,y=rng.uniform(h,W-h,2)
        if np.hypot(x-c,y-c)*PX<rad*2+8: continue
        u=spot(S,x,y,sS)
        if u is not None: Q.append((u,spot(R,x,y,sR)))
        if len(Q)>=120: break
    if len(Q)<40: return dict(err='crowded field')
    Q=np.array(Q); m=np.median(Q,0); e=1.48*np.median(abs(Q-m),0); vS-=m[0]; vR-=m[1]; L=[]; Rb=box(R,1); sb=1.48*np.median(abs(Rb-np.median(Rb)))
    mx=np.maximum.reduce([np.roll(np.roll(Rb,i,0),j,1) for i in range(-3,4) for j in range(-3,4)]); ys,xs=np.nonzero((Rb==mx)&(Rb>30*sb)&(Rb<800*sb))
    for x,y in zip(xs,ys):
        if min(x,y)<12 or max(x,y)>W-13: continue
        q=np.hypot(xx[y-10:y+11,x-10:x+11]-x,yy[y-10:y+11,x-10:x+11]-y)*PX; A=S[y-10:y+11,x-10:x+11]; B=R[y-10:y+11,x-10:x+11]; g=lambda Z: Z[q<3.2].sum()-np.median(Z[(q>5)&(q<7.5)])*(q<3.2).sum(); fr,fs=g(B),g(A)
        if fr>0 and fs>0: L.append((fr,fs))
    if len(L)<12: return dict(err='few stars')
    L=np.array(L); L=L[L[:,0]<np.median(L[:,0])]; k=np.median(L[:,1]/L[:,0]); lo=(vS-2*e[0])/max(vR+2*e[1],1e-9)/k; return dict(sha=round(float(vS/e[0]),1),r=round(float(vR/e[1]),1),E=round(float(vS/max(vR,.5*e[1])/k),2),lo=round(float(lo),2),nq=len(Q))
def one(t):
    if t['q'] in O or time.time()-T0>LIM: return
    try: S=get('CDS/P/SHS',t['ra'],t['dec']); R=get('CDS/P/DECaPS/DR2/r',t['ra'],t['dec']); O[t['q']]=meas(S,R,max(5.,min(t['R']*.6,20.)))
    except Exception as e: O[t['q']]=dict(err='net '+repr(e)[:60])
if __name__=='__main__':
    T0=time.time(); LIM=float(sys.argv[1]); T=json.load(open(sys.argv[2] if len(sys.argv)>2 else 'todo.json')); 
    for k in [k for k,v in O.items() if v.get('err','').startswith('net')]: del O[k]
    n0=len(O)
    with ThreadPoolExecutor(3) as p:
        for i,_ in enumerate(p.map(one,T)):
            if i%50==0: json.dump(dict(O),open(F,'w'))
    json.dump(dict(O),open(F,'w')); print(len(O)-n0,'new,',len(O),'of',len(T),'%.0f s'%(time.time()-T0))
