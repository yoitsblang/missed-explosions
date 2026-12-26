# fast whole-chip reader for fpacked (Rice) images; same answer as sn/fz.rows, ~50x faster.  chip(path) -> (float32 array, header)
import sys,struct,re,os,numpy as np,numba as nb; sys.path.insert(0,'../../sn'); import fz
@nb.njit(cache=True)
def rice(b,nx,nblk,fsb,fsm,w,bp,out):
    last=0
    for i in range(bp): last=(last<<8)|int(b[i])
    if last>=1<<(8*bp-1): last-=1<<(8*bp)
    pos=bp*8; N=len(b)*8; i=0; lim=1<<31
    def_=0
    while i<nx:
        m=min(nblk,nx-i); fs=0
        for _ in range(fsb): fs=(fs<<1)|((int(b[pos>>3])>>(7-(pos&7)))&1); pos+=1
        fs-=1
        if fs<0:
            for k in range(m): out[i+k]=last
            i+=m; continue
        for k in range(m):
            if fs==fsm:
                d=0
                for _ in range(w): d=(d<<1)|((int(b[pos>>3])>>(7-(pos&7)))&1); pos+=1
            else:
                j=0
                while pos<N and ((int(b[pos>>3])>>(7-(pos&7)))&1)==0: j+=1; pos+=1
                pos+=1; d=j
                for _ in range(fs): d=(d<<1)|((int(b[pos>>3])>>(7-(pos&7)))&1); pos+=1
            d=~(d>>1) if d&1 else d>>1
            last+=d
            if last>=lim: last-=1<<32
            elif last<-lim: last+=1<<32
            out[i+k]=last
        i+=m
def chip(p):
    b,L=fz.hdus(p); h,d=L[-1]; nx,ny=h['ZNAXIS1'],h['ZNAXIS2']; off={}; o=0
    for i in range(1,h['TFIELDS']+1):
        t=h[f'TFORM{i}']; m=re.match(r'(\d*)([A-Z])',t); off[h.get(f'TTYPE{i}')]=(o,t); o+=(int(m[1]) if m[1] else 1)*fz.F[m[2]]
    heap=d+h.get('THEAP',h['NAXIS1']*ny); bp=int(h.get('ZVAL2',4)) if h.get('ZNAME2')=='BYTEPIX' else 4; nblk=int(h.get('ZVAL1',32)); fsb,fsm,w={4:(5,25,32),2:(4,14,16),1:(3,6,8)}[bp]; A=np.full((ny,nx),np.nan,np.float32); B=np.frombuffer(b,np.uint8); v=np.empty(nx,np.int64); bl=h.get('ZBLANK',-2147483648)
    c,t=off['COMPRESSED_DATA']; q=t[1] if t[0]=='1' else t[0]
    for y in range(ny):
        r=d+y*h['NAXIS1']; n,a=struct.unpack('>qq' if q=='Q' else '>ii',b[r+c:r+c+(16 if q=='Q' else 8)])
        if n==0: continue
        rice(B[heap+a:heap+a+n],nx,nblk,fsb,fsm,w,bp,v); g=lambda k,z:struct.unpack('>d',b[r+off[k][0]:r+off[k][0]+8])[0] if k in off else h.get(k,z)
        x=v.astype(np.float64)*g('ZSCALE',1)+g('ZZERO',0); x[v<=-2147483640]=np.nan; A[y]=x
    return A,h
if __name__=='__main__':
    import time,glob
    p=sorted(glob.glob('../../sn/exp/*_48.fits.fz'),key=os.path.getmtime)[-1]; chip(p); t=time.time(); A,h=chip(p); print(p,A.shape,round(time.time()-t,2),'s'); t=time.time(); C,_=fz.rows(p,len(fz.hdus(p)[1])-1,1000,1100); print('same as the old reader:',np.nanmax(abs(C-A[1000:1100])),np.isnan(C).sum()==np.isnan(A[1000:1100]).sum(),round(time.time()-t,2),'s for 100 rows')
