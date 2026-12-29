import os,json,numpy as np; from scipy.ndimage import gaussian_filter1d; import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from astropy.io import fits; import sys
import ot
BG='#0b0d12'; BL='#7fb4f0'; OR='#f47230'
def sd(p):
    d=fits.open('sv5/'+p+'.fits')[1].data; n={c.lower():c for c in d.names}; w=10**d[n['loglam']].astype(float); f=d[n['flux']].astype(float); v=d[n['ivar']].astype(float); ok=(v>0)&(w>3800)&(w<9900); return w[ok],gaussian_filter1d(f[ok]*v[ok],3.2)/gaussian_filter1d(v[ok],3.2)
fig,ax=plt.subplots(4,1,figsize=(15,16),facecolor=BG,gridspec_kw=dict(hspace=.42,left=.045,right=.985,top=.965,bottom=.045))
def fin(x,w,g,t,L,lo=.3,hi=99.85,mark=OR):
    x.set_facecolor(BG); x.plot(w,g,c=BL,lw=1); a,b=np.percentile(g,[lo,hi]); d=b-a; x.set_ylim(a-.08*d,b+.32*d); x.set_xlim(3800,9900); x.set_title(t,color='#fff',fontsize=15,loc='left',pad=9)
    for nm,u,dx in L:
        if 3800<u<9900: x.axvline(u,c=mark,lw=1.1,ls=(0,(3,3)),alpha=.9,zorder=0); x.text(u+dx,b+.29*d,nm,color='#fff',fontsize=12,ha='center',va='top',bbox=dict(fc=BG,ec='none',pad=1.5))
    for s in x.spines.values(): s.set_color('#3a4152')
    x.tick_params(colors='#aab2c4',labelsize=11); x.set_yticks([])
N=(('magnesium',2799,0),('oxygen',3728,0),('neon',3869.9,60),('hydrogen',4862.7,-70),('oxygen',5008.2,70),('hydrogen',6564.6,0),('hydrogen',4341.7,0))
w,g=sd('2121p053_59882'); fin(ax[0],w,g,'OX 036, Sloan telescope, 30 October 2022. Lines of gas at redshift 0.589 (listed: 1.941)',[(n,l*1.5891,d) for n,l,d in N])
w,g=sd('1716p686_59710'); fin(ax[1],w,g,'S4 1716+68, Sloan telescope, 2022. Lines of gas at redshift 0.336 (listed: 0.777)',[(n,l*1.3357,d) for n,l,d in N[1:5]+(('hydrogen',6564.6,-70),('sulfur',6725,60))])
P=np.load('spec.npz'); M=json.loads(str(P['meta'])); J=[i for i,m in M.items() if m[0]=='1717+178']
for x,i,k in zip(ax[2:],J,(1,2)):
    f,v=ot.grid(*(P[f'{i}_{q}'].astype(float) for q in 'wfv')); r,iv=ot.prep(f,np.where(ot.BAD,0,v)); s=gaussian_filter1d(r*iv,7)/np.maximum(gaussian_filter1d(iv,7),1e-9); s[ot.BAD|(gaussian_filter1d(iv,7)<=0)]=np.nan; q=np.isfinite(s)&(ot.lam>3900)&(ot.lam<9290); y=np.where(q,s,np.nan)
    x.set_facecolor(BG); fin(x,ot.lam,np.where(q,s,0),f'PKS 1717+177, DESI telescope, night {k} of 2, glare of the jet divided away. Probable lines at redshift 0.6645 (listed: 0.137)',[(n,l*1.6645,d) for n,l,d in N[:2]+N[3:5]],lo=.2,hi=99.9); x.lines[0].set_ydata(y)
ax[3].set_xlabel('color of the light in angstroms: violet on the left, dark red on the right',color='#aab2c4',fontsize=12.5)
fig.savefig('evidence.png',dpi=95,facecolor=BG)
