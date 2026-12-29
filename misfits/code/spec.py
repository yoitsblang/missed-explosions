# one spectrum out of DESI's co-added files by byte ranges: spec.get(survey,program,healpix,targetid) -> {b,r,z:(wave,flux,ivar)}
import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import urllib.request,re,time,numpy as np,threading
U='https://desidata.s3.amazonaws.com/dr1/spectro/redux/iron/healpix/'
def rng(u,a,b):
    e=None
    for k in range(6):
        try:
            d=urllib.request.urlopen(urllib.request.Request(u,headers={'Range':f'bytes={a}-{b-1}','User-Agent':'research script'}),timeout=60).read()
            if d: return d
        except Exception as x: e=x
        time.sleep(1+2*k)
    raise RuntimeError(repr(e))
W={}; L=threading.Lock()
def hdr(u,p):
    b=rng(u,p,p+2880*6); d={}; n=0
    while True:
        if n*2880>=len(b): b+=rng(u,p+len(b),p+len(b)+2880*8)
        k=b[n*2880:(n+1)*2880].decode('ascii','replace'); n+=1; end=False
        for i in range(0,2880,80):
            c=k[i:i+80]
            if c[:8]=='END     ': end=True; break
            if c[8:10]=='= ': v=c[10:]; m=re.match(r"\s*'([^']*)'",v); d[c[:8].strip()]=m[1].strip() if m else v.split('/')[0].strip()
        if end: break
    na=int(d.get('NAXIS',0)); s=abs(int(d.get('BITPIX',8)))//8 if na else 0
    for i in range(1,na+1): s*=int(d[f'NAXIS{i}'])
    s=(s+int(d.get('PCOUNT',0)) if d.get('XTENSION')=='BINTABLE' else s); return d,p+n*2880,p+n*2880+-(-s//2880)*2880
def get(sv,pr,hp,tid):
    u=f'{U}{sv}/{pr}/{hp//100}/{hp}/coadd-{sv}-{pr}-{hp}.fits'; p=0; row=None; o={}
    for _ in range(30):
        d,a,e=hdr(u,p); nm=d.get('EXTNAME','')
        if nm=='FIBERMAP':
            rl,n=int(d['NAXIS1']),int(d['NAXIS2']); assert d['TTYPE1']=='TARGETID' and d['TFORM1'] in('K','1K'); t=np.frombuffer(rng(u,a,a+rl*n),np.uint8).reshape(n,rl)[:,:8].copy().view('>i8').ravel(); i=np.where(t==tid)[0]
            if not len(i): raise RuntimeError('target not in file')
            row=int(i[0])
        m=re.match(r'([BRZ])_(WAVELENGTH|FLUX|IVAR)$',nm)
        if m:
            nx=int(d['NAXIS1']); s=abs(int(d['BITPIX']))//8; f='>f8' if s==8 else '>f4'
            if m[2]=='WAVELENGTH':
                with L: w=W.get(m[1])
                if w is None: w=np.frombuffer(rng(u,a,a+nx*s),f).astype(float); W[m[1]]=w
                o[m[1]]=[w]
            else: o[m[1]].append(np.frombuffer(rng(u,a+row*nx*s,a+(row+1)*nx*s),f).astype('f4'))
        if len(o)==3 and len(o.get('Z',[]))==3: break
        p=e
    return o
if __name__=='__main__':
    t=time.time(); o=get('sv3','dark',10378 if False else 0,0) if False else None
