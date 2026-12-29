import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import json,numpy as np; from scipy.optimize import curve_fit; from scipy.ndimage import gaussian_filter1d
import sys
K=json.load(open('key.json')); t=K[462]; d=np.load(f'sp/{t}.npz'); print(t,{k:d[k].shape for k in d.files})
W=np.concatenate([d[c+'w'] for c in 'BRZ']); F=np.concatenate([d[c+'f'] for c in 'BRZ']).astype(float); V=np.concatenate([d[c+'i'] for c in 'BRZ']).astype(float); o=np.argsort(W); W,F,V=W[o],F[o],V[o]; ok=(V>0); W,F,V=W[ok],F[ok],V[ok]; E=V**-.5
C=299792.458
def g(x,a,mu,s,b,m): return b+m*(x-mu)+a*np.exp(-.5*((x-mu)/s)**2)
def one(l0,z0,sgn,win=60,s0=6,nm=''):
    c=l0*(1+z0); i=abs(W-c)<win
    try: p,cv=curve_fit(g,W[i],F[i],p0=[sgn*2,c,s0,np.median(F[i]),0],sigma=E[i],absolute_sigma=True,maxfev=9000); chi=np.sum(((F[i]-g(W[i],*p))/E[i])**2)/(i.sum()-5); e=np.sqrt(np.diag(cv)*max(1,chi)); print(f'{nm:10s} {l0:8.1f} obs {p[1]:8.2f}+-{e[1]:.2f} z {p[1]/l0-1:.5f}+-{e[1]/l0:.5f} amp {p[0]:.2f} ({abs(p[0]/e[0]):.1f} sigma) width {abs(p[2])/p[1]*C*2.355:.0f} km/s fwhm depth {-p[0]/p[3]*100:.0f}% chi {chi:.2f}'); return p[1]/l0-1,e[1]/l0
    except Exception as x: print(nm,x)
print('emission, narrow'); 
for nm,l,z,w,s in (('[OII]',3728.8,.9956,45,5),('[NeIII]',3869.86,.9955,35,5),('[NeV]',3426.85,.9956,40,5),('Hb',4862.7,.9955,90,20),('[NeV]3346',3346.8,.9956,40,5)): one(l,z,1,w,s,nm)
print('absorption')
for nm,l,z,w,s in (('AlIII',1857.7,1.009,75,12),('MgII',2799.1,1.009,60,12),('HeI3889+H8',3889.8,1.0095,60,14),('CaH+He',3970,1.0095,45,12),('CaK',3934.8,1.0095,30,8),('Hdelta',4102.9,1.0095,55,12),('Hgamma',4341.7,1.0095,55,12),('HeI3188',3188.7,1.0095,45,10),('HeI2945',2946,1.0095,45,10),('FeII2600',2600.2,1.0095,55,12),('NaD?',5891,.5,40,10)): one(l,z,-1,w,s,nm)
