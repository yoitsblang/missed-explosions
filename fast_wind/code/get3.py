# all other Sloan spectra (third, fourth epoch) of chosen quasars; one connection; get3.py <json list of indices> -> ep3.npz
import sys,json,numpy as np; sys.argv=[sys.argv[0]]+sys.argv[1:]
from w1 import S,DD,MM,D,L0,N
sys.path.insert(0,'TOOLS'); from spg import post
import time
def grid(w,f,v):
    f,v,w=np.array(f,float),np.array(v,float),np.array(w,float); v[~np.isfinite(v)|~np.isfinite(f)|(v<0)]=0; f[v<=0]=0; K=np.floor((np.log(w)-L0)/D+.5).astype(int); k=(K>=0)&(K<N); a=np.bincount(K[k],v[k],N); b=np.bincount(K[k],(v*f)[k],N); return (b/np.maximum(a,1e-30)*(a>0)).astype('f4'),a.astype('f4')
O=json.load(open('other.json')); IX=np.load('idx.npy'); L=json.load(open(sys.argv[1])); want=[]
for i in L:
    for x in O[i]:
        if x!=int(MM[i]): want.append((int(i),str(IX['id'][x])))
print('quasars',len(L),'extra spectra',len(want),flush=True); F=[];V=[];K=[];X=[w[1] for w in want]; back={w[1]:w[0] for w in want}
for j in range(0,len(X),50):
    for s in post('spectras',dict(include='sparcl_id,specid,flux,ivar,wavelength',format='json'),X[j:j+50])[1:]:
        f,v=grid(s['wavelength'],s['flux'],s['ivar']); F.append(f);V.append(v);K.append((back[s['sparcl_id']],int(s['specid']),50000+((int(s['specid'])>>24)&0x3fff)))
    time.sleep(.6)
np.savez('ep3.npz',f=np.array(F),v=np.array(V),k=np.array(K,dtype='i8')); print('done',len(F))
