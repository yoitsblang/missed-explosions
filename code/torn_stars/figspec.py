# three galaxies while the flare was on: public DESI spectrum = old galaxy + smooth blue light
import numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from scipy.ndimage import gaussian_filter1d as G
plt.rcParams.update({'font.size':11,'font.family':'DejaVu Sans'}); F,X=plt.subplots(3,1,figsize=(12,12.5))
def sm(y,ok,s): y=np.where(ok,y,0); w=G(ok.astype(float),s); q=G(y,s)/np.maximum(w,.02); return np.where(w>.35,q,np.nan)
q=np.load('sp/aarnmmo_two.npz'); W=q['W']/1.0782933; ok=~q['bad']; g=float(q['n'])*q['S']; B=float(q['a'])*q['B']
fit=np.load('sp/aaxoxod_fit.npz'); fit2=np.load('t21/fit.npz')
def one(a,w,o,h,b,ok,s,t,lab):
    a.plot(w,sm(o,ok&np.isfinite(o),s),color='#333',lw=1,label='during the flare (DESI)'); a.plot(w,sm(h,np.isfinite(h),s),color='#c9853b',lw=1,label=lab); a.plot(w,sm(o-h,ok&np.isfinite(o-h),s*3),color='#7da0d8',lw=1,label='what is left: the flare'); a.plot(w,b,color='#2b59b0',lw=1.6,label='smooth glow that fits it'); a.set_title(t,loc='left',fontsize=11.5,fontweight='bold'); a.set_ylim(0,np.nanpercentile(sm(o,ok&np.isfinite(o),s),99.7)*1.32); a.set_xlim(3300,7600); [a.spines[k].set_visible(False) for k in('top','right')]; a.set_ylabel('brightness'); a.legend(frameon=False,fontsize=9.5,loc='upper left',ncol=4)
    y=a.get_ylim()[1]
    for l,n in((4862.7,'Hβ'),(5008.2,'O III'),(6564.6,'Hα')): a.plot([l,l],[.8*y,.84*y],color='#3a9b7a',lw=1.2); a.text(l,.845*y,n,ha='center',fontsize=9,color='#2c7a60')
one(X[0],W,q['D'],g,B,ok,2,'ZTF19aarnmmo, 19 February 2022, nearly three years after the start','same galaxy in 2004 (SDSS)')
n=fit; one(X[1],n['g'],np.where(n['e']<9,n['o'],np.nan),n['p'][0]*n['T'],n['cont'],np.isfinite(n['o']),4,'ZTF19aaxoxod, 17 October 2021, two and a half years after the start','an average old galaxy')
n=fit2; one(X[2],n['g'],np.where(n['e']<9,n['o'],np.nan),n['p'][0]*n['T'],n['cont'],np.isfinite(n['o']),4,'ZTF21aceftwp, 20 April 2022, seven months after the start','an average old galaxy')
X[2].set_xlabel('wavelength at the galaxy (Å)   —   marks: where gas around a feeding black hole normally shines'); plt.tight_layout(); plt.savefig('out/spectra.jpg',dpi=95,pil_kwargs=dict(quality=88))
