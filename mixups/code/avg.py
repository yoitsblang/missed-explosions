from astropy.io import fits; import numpy as np
o=[]
for f in('HIZ-v1.2','LOZ-v1.1'):
    h=fits.open(f'DATA/misfit/rr/rrtemplate-QSO-{f}.fits')[0]; o.append((np.log(10)*(h.header['CRVAL1']+h.header['CDELT1']*np.arange(h.data.shape[1])),h.data[0].astype(float)))
(a,x),(b,y)=o; g=np.arange(np.log(700),np.log(9600),1e-4*np.log(10)); A=np.interp(g,a,x); Bb=np.interp(g,b,y); m=(g>np.log(1800))&(g<np.log(2300)); Bb*=np.median(A[m])/np.median(Bb[m]); w=np.clip((g-np.log(1800))/(np.log(2300)-np.log(1800)),0,1); np.savez('avg.npz',lw=g,f=A*(1-w)+Bb*w)
