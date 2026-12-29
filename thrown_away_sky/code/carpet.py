# 25 years of night sky: one row per plate or field, in order of time
import numpy as np,glob
from PIL import Image
N=int((np.log(10350)-np.log(3650.))/(1e-4*np.log(10)))+1; L=np.exp(np.log(3650.)+np.arange(N)*1e-4*np.log(10)); S=[];M=[]
g=np.linspace(3850,7000,1500)
def row(s): 
    s=np.where(np.isfinite(s),s,0).astype(float); c=np.cumsum(s); e=np.interp(np.r_[g-1.05,g[-1]+1.05],L,c); return np.interp(g,L,s) if 0 else np.maximum.reduceat(s,np.minimum(np.searchsorted(L,g),N-2))
for f in sorted(glob.glob('old/*.npz')):
    z=np.load(f)
    for s,k in zip(z['s'],z['k']): S.append(row(s)); M.append(k[1])
for f in glob.glob('new/APO_*.npz'):
    z=np.load(f); S.append(row(z['s'])); M.append(int(f.replace('\\','/').split('_')[1]))
S=np.array(S,'f4'); M=np.array(M); o=np.argsort(M,kind='stable'); S=S[o]; M=M[o]; np.savez('carpet.npz',S=S,M=M,g=g); print(S.shape,M.min(),M.max())
