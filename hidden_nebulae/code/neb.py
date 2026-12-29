# hidden nebulae: glowing hydrogen at 1.875 and 4.052 um in the SPHEREx all-sky cube. neb.py <worker> <workers> <list file|plane bmax>
import sys,os,time,glob,json,numpy as np; sys.path.insert(0,'DATA/glow'); from s3 import rng; from hpx import *; from scipy.ndimage import uniform_filter,median_filter,maximum_filter,zoom
IM=8640; PL=512*512*4
LAM=np.array([float(x) for x in [l for l in open('DATA/glow/cube/properties') if l.startswith('data_cube_crval3_arr')][0].split('=')[1].split()])
def key(n): return f'dr1/hips5_cube/hips_20261026/Norder5/Dir{n//10000*10000}/Npix{n}_cube.fits'
def planes(n,a,b): return np.frombuffer(rng(key(n),IM+a*PL,IM+(b+1)*PL-1),'>f4').reshape(b-a+1,512,512).astype('f4')
def pix2sky(n,y,x):   # row y, column x (0-based) of tile n -> ra, dec ; orientation proved by known stars
    X,Y=ORI(np.asarray(x),np.asarray(y)); q=np.zeros(np.shape(X),'i8')
    for i in range(9): q|=((X>>i)&1)<<(2*i)|((Y>>i)&1)<<(2*i+1)
    return nest2ang(16384,n*262144+q)
def ORI(x,y): return 511-y,x      # HiPS convention (checked in ori.py)
def cont(A,k0,ks,ln):  # straight line through the neighbour channels, evaluated at wavelength ln
    l=LAM[ks]-ln; M=np.linalg.pinv(np.c_[np.ones(len(ks)),l])[0]; return np.tensordot(M,np.stack([A[k-k0] for k in ks]),1)
def lines(n):
    p=planes(n,36,43); b=planes(n,71,78); CP=cont(p,36,[36,37,42,43],1.875); LP=(p[39-36]+p[40-36]-2*CP)/1.04; CB=cont(b,71,[71,72,77,78],4.052); LB=(b[74-71]+b[75-71]-2*CB)/1.02; return LP,CP,LB,CB
def z(L,C,sm=3,bg=33):
    bad=~np.isfinite(L)|~np.isfinite(C); L=np.where(bad,0,L); C=np.where(bad,np.nanmedian(C[~bad]) if (~bad).any() else 0,C); w=uniform_filter((~bad).astype('f4'),sm); S=uniform_filter(L,sm)/np.maximum(w,.2); K=uniform_filter(C,sm); d=S[2::4,2::4]; B=zoom(median_filter(d,bg//4|1,mode='nearest'),4,order=1)[:512,:512]; kb=zoom(median_filter(K[2::4,2::4],bg//4|1,mode='nearest'),4,order=1)[:512,:512]; r=S-B; e=np.maximum(K-kb,0)
    a=abs(r); s0=1.4826*zoom(median_filter(a[2::4,2::4],bg//4|1,mode='nearest'),4,order=1)[:512,:512]; m=e>5*np.median(np.abs(K-kb)); al=1.4826*np.median(a[m]/e[m]) if m.sum()>200 else .1; s=np.sqrt(np.maximum(s0,1e-4)**2+(1.5*al*e)**2); return r/s*(w>.7),r,e,K,al
def one(n):
    LP,CP,LB,CB=lines(n); zp,rp,ep,kp,ap=z(LP,CP); zb,rb,eb,kb,ab=z(LB,CB); q=np.minimum(zp,zb); O=[]
    for sc,mode in ((q,'both'),(np.where(zp<4,zb,0),'red')):
        t=4 if mode=='both' else 8; pk=(maximum_filter(sc,7)==sc)&(sc>t); ys,xs=np.nonzero(pk); o=np.argsort(-sc[ys,xs])[:200]
        for y,x in zip(ys[o],xs[o]):
            if min(y,x)<2 or max(y,x)>509: continue
            ra,de=pix2sky(n,y,x); O.append(dict(n=int(n),y=int(y),x=int(x),ra=round(float(ra),5),de=round(float(de),5),m=mode,zp=round(float(zp[y,x]),1),zb=round(float(zb[y,x]),1),P=round(float(rp[y,x]),4),B=round(float(rb[y,x]),4),cp=round(float(ep[y,x]),4),cb=round(float(eb[y,x]),4),Kp=round(float(kp[y,x]),3),Kb=round(float(kb[y,x]),3)))
    zp,rp,ep,kp,_=z(LP,CP,9,121); zb,rb,eb,kb,_=z(LB,CB,9,121); sc=np.minimum(zp,zb); pk=(maximum_filter(sc,21)==sc)&(sc>4)&(rb>1.1*rp); ys,xs=np.nonzero(pk); o=np.argsort(-sc[ys,xs])[:60]
    for y,x in zip(ys[o],xs[o]):
        ra,de=pix2sky(n,y,x); O.append(dict(n=int(n),y=int(y),x=int(x),ra=round(float(ra),5),de=round(float(de),5),m='big',zp=round(float(zp[y,x]),1),zb=round(float(zb[y,x]),1),P=round(float(rp[y,x]),4),B=round(float(rb[y,x]),4),cp=round(float(ep[y,x]),4),cb=round(float(eb[y,x]),4),Kp=round(float(kp[y,x]),3),Kb=round(float(kb[y,x]),3)))
    return O,(ap,ab)
if __name__=='__main__':
    w,W=int(sys.argv[1]),int(sys.argv[2]); bm=float(sys.argv[3]); mx=int(sys.argv[4]) if len(sys.argv)>4 else 99999; ra,de=nest2ang(32,np.arange(12288)); l,b=gal(ra,de); p=np.random.default_rng(7).permutation(12288); p=p[abs(b[p])<bm]; fn=f'out/c_{w}.jsonl'; done=set()
    for f in glob.glob('out/c_*.jsonl'):
        for r in open(f): done.add(json.loads(r)['tile'])
    J=[int(n) for i,n in enumerate(p[:mx]) if i%W==w and int(n) not in done]; t0=time.time(); F=open(fn,'a')
    for c,n in enumerate(J):
        try: O,al=one(n); F.write(json.dumps(dict(tile=n,l=round(float(l[n]),2),b=round(float(b[n]),2),al=[round(float(a),4) for a in al],c=O))+'\n'); F.flush()
        except Exception as e: print('ERR',n,repr(e)[:150],flush=True)
        if c%20==19: print(c+1,len(J),round((time.time()-t0)/(c+1),2),'s/tile',time.strftime('%H:%M'),flush=True)
        if os.path.exists('STOP'): break
