import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import json,pickle,numpy as np; from scipy.ndimage import gaussian_filter1d; import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from matplotlib.colors import LinearSegmentedColormap
C=299792.458; D=2.3e-4; G0=np.log(2560.); M=3050; BG='#0b0d12'
R={a['t']:a for g in range(6) for a in json.load(open(f'r_real_{g}.json'))['out']}; S={}
for g in range(6): S.update(pickle.load(open(f'r_real_{g}.pkl','rb')))
F=sorted(json.load(open('final.json')),key=lambda o:-o['v_he3889']); V=np.arange(-7500,7501,50.); n=len(F)
def row(o,l):
    r,iv=[a.astype(float) for a in S[o['t']][:2]]; g=gaussian_filter1d(r*iv,2)/np.maximum(gaussian_filter1d(iv,2),1e-9); g[gaussian_filter1d((iv>0)*1.,2)<.4]=np.nan; v=C*(np.exp(np.arange(M)*D+G0-np.log(l)-R[o['t']]['dz']/C)-1); y=np.interp(V,v,g,left=np.nan,right=np.nan); q=(abs(V-o['v_he3889'])>900); return y-np.nanmedian(y[q]) if np.isfinite(y[q]).any() else y
cm=LinearSegmentedColormap.from_list('f',['#fff4d6','#ffb347','#d8572a','#5a1f3d','#141a2b','#0b0d12','#0b0d12'])
fig,ax=plt.subplots(1,2,figsize=(16,12.5),facecolor=BG,gridspec_kw=dict(wspace=.06,left=.045,right=.985,top=.83,bottom=.085))
for x,l,dm,t in zip(ax,(3889.75,3188.67),(.26,.13),('Violet line of helium (3889 angstroms)','Second line of helium (3188 angstroms)')):
    A=np.array([row(o,l) for o in F]); A=np.repeat(A,6,0); A[5::6]=np.nan; im=x.imshow(np.ma.masked_invalid(A),aspect='auto',cmap=cm,vmin=-dm,vmax=dm*.35,extent=(V[0],V[-1],n,0),interpolation='nearest'); cm.set_bad(BG); x.set_facecolor(BG)
    x.axvline(0,c='#fff',lw=1.2,ls=(0,(4,4)),alpha=.75); x.set_yticks([]); x.set_xticks([-6000,-4000,-2000,0,2000,4000,6000]); x.set_xticklabels(['6,000','4,000','2,000','0','2,000','4,000','6,000']); x.tick_params(colors='#aab2c4',labelsize=12); x.set_title(t,color='#e4e7ee',fontsize=15,pad=10)
    for s in x.spines.values(): s.set_color('#3a4152')
    x.set_xlabel('speed of the gas in kilometers per second',color='#aab2c4',fontsize=13); x.text(-7200,.6,'blown toward us,\naway from the black hole',color='#ffcf87',fontsize=14,va='top',ha='left'); x.text(7200,.6,'falling into\nthe black hole',color='#9fb6e8',fontsize=14,va='top',ha='right')
fig.text(.045,.965,'Gas flies out. We never caught it falling in.',color='#fff',fontsize=29,weight='bold',va='top'); fig.text(.045,.915,'Each row is the light of one quasar. The bright streak is helium gas in front of its black hole. In 54 of 58 it flies outward,\nin 4 it stands still. Among 19,040 quasars not one shows helium falling in. The two lines agree in 51 of 55 cases.',color='#c3c9d6',fontsize=14.5,va='top',linespacing=1.45)
fig.savefig('water.png',dpi=95,facecolor=BG)
