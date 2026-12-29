# DESI's own quasar catalogue: which misfits stand in it, and with what redshift?
import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import urllib.request,re,numpy as np,glob,time
from concurrent.futures import ThreadPoolExecutor
U='https://desidata.s3.amazonaws.com/dr1/survey/catalogs/dr1/QSO/iron/QSO_cat_iron_cumulative_v0.fits'
def rng(a,b):
    for k in range(8):
        try:
            d=urllib.request.urlopen(urllib.request.Request(U,headers={'Range':f'bytes={a}-{b-1}','User-Agent':'research script'}),timeout=120).read()
            if len(d)==b-a: return d
        except Exception as e: err=e
        time.sleep(2+3*k)
    raise RuntimeError(err)
h=rng(0,288000); p=0; H=[]
while len(H)<2:
    c=[]; 
    while True:
        blk=h[p:p+2880]; p+=2880; cc=[blk[i:i+80].decode('ascii','replace') for i in range(0,2880,80)]; c+=cc
        if any(x[:8]=='END     ' for x in cc): break
    d={x[:8].strip():x[10:].split(' /')[0].strip().strip("'").strip() for x in c if x[8:10]=='= '}; H.append(d)
d=H[1]; T={'L':'S1','B':'u1','I':'>i2','J':'>i4','K':'>i8','E':'>f4','D':'>f8'}; dt=[]
for i in range(1,int(d['TFIELDS'])+1):
    f=d[f'TFORM{i}']; m=re.match(r'(\d*)([A-Z])',f); n=int(m[1] or 1); k=m[2]; dt.append((d[f'TTYPE{i}'],f'S{n}') if k=='A' else (d[f'TTYPE{i}'],T[k]) if n==1 else (d[f'TTYPE{i}'],T[k],(n,)))
dt=np.dtype(dt); n=int(d['NAXIS2']); assert dt.itemsize==int(d['NAXIS1']),(dt.itemsize,d['NAXIS1']); print(n,dt.names)
C=['TARGETID','Z','ZERR','ZWARN','COADD_FIBERSTATUS','TARGET_RA','TARGET_DEC','EBV','FLUX_G','FLUX_R','FLUX_Z','FLUX_W1','FLUX_W2','TSNR2_QSO','SPECTYPE','Z_RR','Z_QN','SURVEY','PROGRAM','MORPHTYPE']; C=[c for c in C if c in dt.names]
B=int(12e6)//dt.itemsize; O=[]; t0=time.time(); N=-(-n//B)
for i in range(N):
    a=i*B; b=min(n,a+B); r=np.frombuffer(rng(p+a*dt.itemsize,p+b*dt.itemsize),dt); m=(r['Z']>2.45)&(r['Z']<4.25)&(r['FLUX_R']>5.75)&(r['COADD_FIBERSTATUS']==0); O.append(r[C][m].copy())
    if i%5==0: print(i,N,sum(map(len,O)),round(time.time()-t0),'s',flush=True)
R=np.concatenate(O); np.save('desi.npy',R); print('done',n,len(R),len(np.unique(R['TARGETID'])))
