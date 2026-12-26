import numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from scipy.ndimage import gaussian_filter1d as G
F=np.load('spec_found.npy',allow_pickle=True); A=[f for f in F if 'origflux0' in f and 'orignoise0' in f]; z=.95025; W=np.concatenate([f['origwave'] for f in A]); Y=np.concatenate([f['origflux0'] for f in A]); E=np.concatenate([f['orignoise0'] for f in A]); M=F[4]; print(W.min(),W.max(),np.nanmedian(Y),np.nanmedian(E),E[:5])
L={'CII] 2326':2326,'FeII 2600':2600,'MgII 2796':2796.35,'MgII 2803':2803.5,'[NeV] 3426':3426.8,'[OII] 3727':3728.8,'[NeIII] 3869':3869.9,'H8':3890,'CaK':3934.8,'CaH':3969.6,'Hδ':4102.9,'Hγ':4341.7,'[OIII] 4363':4364.4,'Hβ':4862.7,'[OIII] 4959':4960.3,'[OIII] 5007':5008.2,'CIII] 1909':1908.7}
f,a=plt.subplots(3,1,figsize=(20,13)); i=np.argsort(W); W,Y,E=W[i],Y[i],E[i]
a[0].plot(W/(1+z),G(np.nan_to_num(Y),6),lw=.6,color='#333'); a[0].plot(M['origwave']/(1+z),M['origflux0'],lw=.7,color='#d1495b'); a[0].set_ylim(-1,np.nanpercentile(G(np.nan_to_num(Y),6),99.8)*1.2)
for n,l in L.items():
    if W[0]<l*(1+z)<W[-1]: a[0].axvline(l,color='#3b7',lw=.5); a[0].text(l,a[0].get_ylim()[1]*.92,n,rotation=90,fontsize=7)
for b,(c,w) in zip((a[1],a[2]),((2800,150),(5000,130))):
    q=abs(W/(1+z)-c)<w; b.plot(W[q]/(1+z),G(np.nan_to_num(Y),2)[q],lw=.7,color='#333'); b.set_ylim(np.nanpercentile(Y[q],1),np.nanpercentile(G(np.nan_to_num(Y),2)[q],99.9)*1.1); [b.axvline(l,color='#3b7',lw=.5) for l in L.values() if abs(l-c)<w]
plt.tight_layout(); plt.savefig('spec.png',dpi=60)
C=lambda l:(l*(1+z))
def line(l,w=8,cl=60):
    q=abs(W/(1+z)-l)<w; c=(abs(W/(1+z)-l)>w*1.5)&(abs(W/(1+z)-l)<cl)&(E>0)&np.isfinite(E); k=np.nanmedian(Y[c]); dw=np.gradient(W)[q]; fl=np.nansum((Y[q]-k)*dw); er=np.nansqrt=np.sqrt(np.nansum((E[q]*dw)**2)); return round(float(fl),2),round(float(er),2),round(float(k),3),round(float(fl/k/(1+z)),1)
for n,l in L.items():
    if W[0]+50<C(l)<W[-1]-20: print(n,line(l))
