# the gas that falls: every line of number 463 on one speed scale, zero = the galaxy's own oxygen and neon gas
import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import json,numpy as np; from scipy.ndimage import gaussian_filter1d; import poster as P; from PIL import Image
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; plt.rcParams['font.family']='Segoe UI'
t=P.T(463); d=np.load(f'sp/{t}.npz'); Z0=.9955; C=299792.458; BG='#0b0d12'; S=[]
for c in 'BRZ':
    w,f,i=d[c+'w'],d[c+'f'].astype(float),d[c+'i'].astype(float); S.append((w,f,i))
def prof(l0,sm):
    x=l0*(1+Z0)
    w,f,i=max(((w,f,i) for w,f,i in S if w[0]<x*.985 and w[-1]>x*1.012),key=lambda q:np.median(q[2][abs(q[0]/x-1)<.02]),default=S[2]); v=(w/x-1)*C; m=(abs(v)<9500)&(i>0); v,f,i=v[m],f[m],i[m]
    g=gaussian_filter1d(f*i,sm)/gaussian_filter1d(i,sm); e=((v<-5200)&(v>-9000))|((v>5200)&(v<9000)); p=np.polyfit(v[e],g[e],1); return v,g/np.polyval(p,v)
em=[('oxygen  [O II]',3728.8,6),('neon  [Ne III]',3869.86,6)]
ab=[('aluminium  Al III',1857.7,5),('magnesium  Mg II',2799.1,4),('helium + hydrogen  3889 Å',3889.8,6),('helium  3188 Å',3188.7,7),('hydrogen  H-delta',4102.9,8)]
fig=plt.figure(figsize=(15,9.2),facecolor=BG); a=fig.add_axes([.30,.10,.66,.74],facecolor=BG); y=0
for k,(nm,l,s) in enumerate(ab[::-1]+em[::-1]):
    v,g=prof(l,s); emi=(nm,l,s) in em; col='#00b894' if emi else '#f47230'; amp={'aluminium  Al III':1.6,'magnesium  Mg II':1.7}.get(nm,4.6 if not emi else 4.6); q=(g-1)*amp; m=abs(v)<7000
    q=np.clip(q,-1.05,1.05); a.fill_between(v[m],y,y+q[m],color=col,alpha=.28,lw=0); a.plot(v[m],y+q[m],c=col,lw=2); a.axhline(y,color='#2a2f3b',lw=.8,zorder=0); a.text(-6900,y+.17,nm,color='#e8ebf2',fontsize=14); y+=1.12
a.axvline(0,color='#cfd6e4',lw=1.2,ls=(0,(5,4))); a.axvline(2010,color='#f47230',lw=1.2,ls=(0,(5,4))); a.set_xlim(-7000,7000); a.set_ylim(-1.05,y-.05)
a.text(-120,y-.1,'its own galaxy: 0',color='#cfd6e4',fontsize=13,ha='right',va='bottom'); a.text(2130,y-.1,'2,000 km/s toward the black hole',color='#f9a273',fontsize=13,va='bottom')
a.set_xlabel('speed along our line of sight (km/s); right = moving away from us, toward the light source',color='#aab2c5',fontsize=13); a.set_yticks([]); a.tick_params(colors='#aab2c5',labelsize=12); [s.set_visible(False) for s in a.spines.values()]
b=fig.add_axes([.03,.40,.235,.235*15/9.2]); b.imshow(np.asarray(P.sky(t).resize((720,720),Image.LANCZOS))); b.set_xticks([]); b.set_yticks([]); [s.set_color('#3a4050') for s in b.spines.values()]
fig.text(.03,.945,'Gas falling into a black hole',color='#f0f2f8',fontsize=30,weight='bold'); fig.text(.03,.900,'Quasar J224300.09-104544.1, light travel time about 7.7 billion years. Five absorption lines, one speed: the gas between us and the light moves inward.',color='#aab2c5',fontsize=14.5)
fig.text(.03,.355,'The quasar (blue dot, middle).\nPicture 36 arcseconds wide.',color='#aab2c5',fontsize=12.5,va='top')
fig.text(.03,.27,'Green: glowing gas of the galaxy\naround it. This sets the zero.\n\nOrange: gas in front of the bright\ndisk, which swallows light.\nIn nearly every other quasar\nthis gas is blown outward (left).',color='#cfd6e4',fontsize=12.5,va='top')
fig.text(.03,.022,'Spectrum: DESI Data Release 1 (CC BY 4.0). Picture: DESI Legacy Imaging Surveys. Measured by Brandon Lang with Claude, an AI by Anthropic, 29 December 2026. Not peer reviewed.',color='#7c8498',fontsize=10.5)
plt.savefig('sh/falling_gas.png',dpi=110,facecolor=BG)
