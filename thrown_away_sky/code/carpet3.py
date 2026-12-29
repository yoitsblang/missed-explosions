import numpy as np; import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
plt.rcParams['font.family']='Segoe UI'; BG='#0b0d12'; z=np.load('carpet.npz'); S=z['S']; M=z['M']; g=z['g']
def rgb(w): P=[380,440,490,510,580,645,700]; return np.stack([np.interp(w,P,[.35,.25,0,0,1,1,.75]),np.interp(w,P,[0,.05,1,1,1,0,0]),np.interp(w,P,[.9,1,1,.1,0,0,.05])],-1)
c=np.nanmedian(S[:,(g>5250)&(g<5400)],1); A=np.where(M<55100,2.25,1)*np.pi; ok=(c>0)&(c/A<8); S=S[ok]/c[ok][:,None]; M=M[ok]; Y=2000+(M-51544)/365.25; n=len(S); print(n)
# rows bundled in equal pieces of a year's nights: 60 rows for every year
im=[];lab=[]
for y in range(2000,2026):
    k=np.where((Y>=y)&(Y<y+1))[0]
    if len(k)<8: continue
    h=max(14,min(70,len(k)//5)); lab.append((y,len(im),h)); e=np.linspace(0,len(k),h+1).astype(int)
    for a,b in zip(e[:-1],e[1:]): im.append(np.median(S[k[a:max(b,a+1)]],0))
T=np.array(im); v=np.clip(np.log10(np.clip(T,.4,None)/.6)/1.9,0,1)**.9; I=np.clip(rgb(g/10)[None]*v[...,None]*1.15+np.clip(v-.8,0,1)[...,None]*2,0,1)
fig=plt.figure(figsize=(14,15),facecolor=BG); ax=fig.add_axes([.07,.07,.90,.80]); ax.imshow(I,aspect='auto',extent=(385,700,len(T),0),interpolation='bilinear')
ax.set_yticks([a+h/2 for y,a,h in lab]); ax.set_yticklabels([str(y) for y,a,h in lab],color='#c9d1dc',fontsize=11); ax.tick_params(length=0,colors='#8a94a3'); ax.set_xticks([400,450,500,550,600,650,700]); ax.set_xticklabels(['400','450','500','550','600','650','700 nm'],fontsize=12); [s.set_visible(False) for s in ax.spines.values()]
for x,l,c in ((435.8,'mercury\nlamps','#a9b8ff'),(498.1,'sodium\nlamps','#ffe08a'),(546.1,'mercury\nlamps ','#c8f79a'),(557.7,'  green\n  oxygen','#dfff9a'),(568.6,'  sodium\n  lamps','#ffe08a'),(589.3,'sodium','#ffd070'),(631.5,'red\noxygen','#ff9a86'),(656.3,'hydrogen','#ff8a7a')):
    ha='right' if x==546.1 else 'left' if x in(557.7,) else 'center'; X=x if x!=568.6 else 573
    ax.annotate(l.strip(),(x,-3),(X if ha!='right' else x-1,-16),ha=ha,va='bottom',color=c,fontsize=11.5,arrowprops=dict(arrowstyle='-',color=c,lw=.8),annotation_clip=False) if x!=557.7 else ax.annotate('oxygen',(x,-3),(x,-46),ha='center',va='bottom',color=c,fontsize=11.5,arrowprops=dict(arrowstyle='-',color=c,lw=.8),annotation_clip=False)
fig.text(.07,.965,'25 years of night sky',color='white',fontsize=30,weight='bold'); fig.text(.07,.942,'The light a galaxy survey throws away: %s looks at the empty sky, 2000 to 2025, from top to bottom.'%format(n,','),color='#c9d1dc',fontsize=14)
fig.text(.07,.022,'Data: Sloan Digital Sky Survey, sky column of the public spectra, Apache Point Observatory, New Mexico. Every row is a few neighboring nights, each scaled to the same background.\nBrandon Lang with Claude, an AI by Anthropic, 29 December 2026.',color='#8a94a3',fontsize=10.5); fig.savefig('carpet.png',dpi=110,facecolor=BG)
