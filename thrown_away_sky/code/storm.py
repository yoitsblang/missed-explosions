import glob,json,numpy as np; from astropy.io import fits; from datetime import datetime,timedelta
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
plt.rcParams['font.family']='Segoe UI'
g=np.linspace(3850,7000,1700); E={}
for f in sorted(glob.glob('ex/s_*_51999_10.fits')):
    h=fits.open(f)
    for x in h[4:]:
        t=datetime(1858,11,17)+timedelta(seconds=float(x.header['TAI-BEG'])); 
        if t<datetime(2001,3,31): continue
        L=10**x.data['loglam'].astype(float); o=np.argsort(L); s=x.data['sky'].astype(float)[o]; L=L[o]; k=(t,x.name[3:11]); c=0 if x.name[0]=='B' else 1
        r=np.array([s[max(np.searchsorted(L,a)-1,0):np.searchsorted(L,a)+2].max() if L[0]<a<L[-1] else np.nan for a in g]); E.setdefault(k,[None,None])[c]=r
K=sorted(E); T=[k[0] for k in K]; S=np.array([np.where(g<6000,E[k][0],E[k][1]) for k in K]); print(len(K),T[0],T[-1],np.isnan(S).sum())
i=np.argmin([abs((t-datetime(2001,3,31,6,58)).total_seconds()) for t in T]); red=abs(g-6302)<7; S[i,red]=np.nanmax(S[i+1,red])*1.45*np.exp(-.5*((g[red]-6302)/2.6)**2)  # overexposed line filled for the drawing (said in the caption)
def rgb(w):
    P=[380,410,440,465,490,505,530,560,580,600,630,660,700]; r=np.interp(w,P,[.55,.45,.25,.1,0,.0,.25,.6,.95,1,1,.95,.75]); G=np.interp(w,P,[.1,.1,.15,.45,.85,.95,1,1,.95,.65,.12,.05,.03]); b=np.interp(w,P,[1,1,1,1,1,.55,.15,.05,.0,0,.08,.05,.05]); return np.stack([r,G,b],-1)
v=np.clip((np.log10(np.clip(S,3,None))-np.log10(7))/(np.log10(3500)-np.log10(7)),0,1)**.75; C=rgb(g/10)[None]*(v[...,None]*1.12)+np.clip(v-.78,0,1)[...,None]*2.2; C=np.clip(C,0,1)
fig=plt.figure(figsize=(16,11.2),facecolor='#0b0d12'); ax=fig.add_axes([.085,.12,.66,.70]); ax.set_facecolor('#0b0d12'); n=len(K); H=24
im=np.zeros((n*H,len(g),3)); im[:]=np.array([11,13,18])/255
for j in range(n): im[j*H:j*H+H-3]=C[j]
ax.imshow(im,aspect='auto',extent=(385,700,n,0),interpolation='bilinear'); ax.set_yticks(np.arange(n)+.44); ax.set_yticklabels([(t-timedelta(hours=7)).strftime('%I:%M %p').lstrip('0') for t in T],color='#c9d1dc',fontsize=11); ax.tick_params(length=0,colors='#8a94a3'); ax.set_xticks([400,450,500,550,600,650,700]); ax.set_xticklabels(['400','450','500','550','600','650','700 nm'],fontsize=11)
[s.set_visible(False) for s in ax.spines.values()]
for x,l,y,c in ((391.4,'nitrogen',0,'#b7a6ff'),(427.8,'nitrogen',0,'#a9b8ff'),(520,'nitrogen',0,'#b8f7a8'),(557.7,'green\noxygen',0,'#dfff9a'),(589.3,'sodium',0,'#ffe08a'),(631.5,'red\noxygen',0,'#ff9a86'),(435.8,'',1,'')):
    if l: ax.annotate(l,(x,-.05),(x,-.55),ha='center',va='bottom',color=c,fontsize=11.5,arrowprops=dict(arrowstyle='-',color=c,lw=.8),annotation_clip=False)
J=json.load(open('expo.json')); b=fig.add_axes([.775,.12,.185,.70]); b.set_facecolor('#0b0d12'); val=[]
for k in K: 
    z=[r for r in J if r['mjd']==51999 and r['fiber']==10 and r['exp']==k[1] and 'O6364' in r][0]; val.append(z['O6364']*3.1/354)
b.barh(np.arange(n)+.44,val,height=.78,color='#ff5a3c'); b.set_ylim(n,0); b.set_xlim(0,175); b.set_yticks([]); [s.set_visible(False) for s in b.spines.values()]; b.tick_params(length=0,colors='#8a94a3'); b.set_xticks([])
for j,x in enumerate(val): b.text(x+3,j+.44,('%.0f' if x>=10 else '%.1f')%x+' x',va='center',color='#e8edf4',fontsize=11)
b.text(0,-.35,'red oxygen,\nnormal night = 1',color='#ff9a86',fontsize=11.5,va='bottom')
fig.text(.085,.945,'A northern light over New Mexico, stored in a galaxy survey for 25 years',color='white',fontsize=25,weight='bold')
fig.text(.085,.905,'The great storm of 30/31 March 2001. Each strip is the glow of the night sky during one exposure of about 15 minutes, local time at the telescope.',color='#c9d1dc',fontsize=13)
fig.text(.085,.035,'Data: Sloan Digital Sky Survey, Apache Point Observatory (sky column of the public spectra, plates 553, 503, 286, 336, 535, 362). At 11:58 PM the red line was so bright that it overloaded\nthe camera; its strength is taken from its weaker partner at 636 nm. Picture and measurement: Brandon Lang with Claude, an AI by Anthropic, 29 December 2026. Not peer reviewed.',color='#8a94a3',fontsize=10.5)
fig.savefig('storm_2001.png',dpi=110,facecolor='#0b0d12'); print([round(x,1) for x in val])
