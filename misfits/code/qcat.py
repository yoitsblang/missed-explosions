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
A=np.concatenate([np.load(f)['A']['TARGETID'] for f in sorted(glob.glob('z_*.npz'))]); K=np.concatenate([np.load(f)['K']['TARGETID'] for f in sorted(glob.glob('z_*.npz'))]); W=np.unique(np.concatenate([A,K]))
B=int(24e6)//dt.itemsize
def one(i):
    a=i*B; b=min(n,a+B); r=np.frombuffer(rng(p+a*dt.itemsize,p+b*dt.itemsize),dt); return r[np.isin(r['TARGETID'],W)].copy()
with ThreadPoolExecutor(3) as ex: R=np.concatenate(list(ex.map(one,range(-(-n//B)))))
np.save('qcat.npy',R); print('misfits',len(np.unique(A)),'in the quasar catalogue',np.isin(np.unique(A),R['TARGETID']).sum(),'controls',len(np.unique(K)),np.isin(np.unique(K),R['TARGETID']).sum())
