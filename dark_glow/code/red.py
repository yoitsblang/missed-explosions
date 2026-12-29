# sky tiles -> average brightness of the star-free sky in 102 colours, 4x4 blocks per tile. red.py <worker> <workers> <threads> [max]
import sys,time,os,glob,numpy as np,threading; sys.path.insert(0,'TOOLS'); from s3 import rng; from hpx import *; from concurrent.futures import ThreadPoolExecutor as T,as_completed
IM,NH,FL=8640,106971840,213940800; PL=512*512*4; BL=np.array([50,51]); OK=np.array([k for k in range(102) if k not in(50,51)]); YB,XB=np.mgrid[:512,:512]//128; BK=(YB*4+XB).ravel()
def key(n): return f'dr1/hips5_cube/hips_20261026/Norder5/Dir{n//10000*10000}/Npix{n}_cube.fits'
def one(n):
    k=key(n); b=rng(k,2880,IM+102*PL-1,300); H={}
    for i in range(0,5760,80):
        c=b[i:i+80].decode('latin1')
        if c[8:10]=='= ' and c[:8].strip() in('CRPIX1','CRPIX2','ORDER','NPIX'): H[c[:8].strip()]=float(c[10:].split('/')[0])
    assert int(H['NPIX'])==n; a=np.frombuffer(b,'>f4',102*512*512,5760).reshape(102,-1).astype('f4'); src=np.zeros(512*512,bool)
    for p in(10,40,70,90): src|=(np.frombuffer(rng(k,FL+p*PL,FL+(p+1)*PL-1),'>i4')&(1<<21))!=0
    fin=np.isfinite(a[OK]).all(0); B=np.where(fin,np.nan_to_num(a[OK[OK<60]]).mean(0),np.nan); g=fin&~src; r=dict(n=n,cr=(H['CRPIX1'],H['CRPIX2']),nfin=fin.sum(),nsrc=src.sum())
    med=np.full((16,102),np.nan,'f4')
    for q in range(16):
        s=(BK==q)&fin
        if s.sum()>500: med[q,OK]=np.median(a[np.ix_(OK,np.nonzero(s)[0][::3])],1)
    r['med']=med; mean=np.full((16,102),np.nan,'f4'); cnt=np.zeros(16,'i4'); Bm=np.full(16,np.nan,'f4'); sig=np.full(102,np.nan,'f4')
    if g.sum()>3000:
        x=B[g]; m=np.median(x); sd=1.4826*np.median(abs(x-m)); g&=(B<m+3*sd)&(B>m-5*sd); ix=np.nonzero(g)[0]; ix=ix[np.argsort(BK[ix],kind='stable')]; A=a[np.ix_(OK,ix)]; m=np.median(A[:,::7],1); sd=1.4826*np.median(abs(A[:,::7]-m[:,None]),1); w=abs(A-m[:,None])<5*sd[:,None]; cnt=np.bincount(BK[ix],minlength=16); e=np.r_[0,np.cumsum(cnt)[:-1]]; u=cnt>200
        sw=np.add.reduceat(w,np.minimum(e,len(ix)-1),axis=1,dtype='f8'); sa=np.add.reduceat(np.where(w,A,0),np.minimum(e,len(ix)-1),axis=1,dtype='f8'); mean[np.ix_(u,OK)]=(sa/np.maximum(sw,1)).T[u]; sig[OK]=sd; Bm=np.array([B[ix[e[q]:e[q]+cnt[q]]].mean() if u[q] else np.nan for q in range(16)],'f4')
    r.update(mean=mean,cnt=cnt,B=Bm,sig=sig); return r
def order():
    ra,de=nest2ang(32,np.arange(12288)); l,b=gal(ra,de); p=np.random.default_rng(20261228).permutation(12288); return np.r_[p[abs(b[p])>15],p[abs(b[p])<=15]]
if __name__=='__main__':
    w,W,th=map(int,sys.argv[1:4]); mx=int(sys.argv[4]) if len(sys.argv)>4 else 99999; done=set()
    for f in glob.glob('out/s_*.npz'): done|=set(np.load(f)['n'].tolist())
    J=[int(n) for i,n in enumerate(order()) if i%W==w and int(n) not in done][:mx]; buf=[]; t0=time.time(); c=0
    def save():
        global buf
        if buf: np.savez(f'out/s_{w}_{int(time.time())}.npz',**{k:np.array([r[k] for r in buf]) for k in buf[0]}); buf=[]
    with T(th) as ex:
        it=iter(J); Q=set(); 
        for n in it:
            Q.add(ex.submit(one,n))
            if len(Q)>=th+1:
                d=next(as_completed(Q)); Q.remove(d)
                try: buf.append(d.result()); c+=1
                except Exception as e: print('ERR',repr(e)[:150],flush=True)
                if len(buf)>=40: save(); print(c,round((time.time()-t0)/c,2),'s/tile',time.strftime('%H:%M'),flush=True)
            if os.path.exists('STOP'): break
        for d in as_completed(Q):
            try: buf.append(d.result()); c+=1
            except Exception as e: print('ERR',repr(e)[:150],flush=True)
    save(); print('end',c,round(time.time()-t0),flush=True)
