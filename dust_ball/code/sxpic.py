import json,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11})
P=[('ball','The round ball','#257de0'),('d200','Another dust cloud (no. 200)','#f47230'),('g5','A galaxy (no. 5)','#00b894')]
def flat(L,l0=3.29):   # same line through both sides as in the rule
    if len(L)<16: return None
    a=np.array([x[:2] for x in L]); l,v=a[:,0],a[:,1]; s=((l>l0-.24)&(l<l0-.10))|((l>l0+.15)&(l<l0+.31))
    if s.sum()<5: return None
    return np.c_[l,(v-np.polyval(np.polyfit(l[s],v[s],1),l))*1000]
fig,ax=plt.subplots(1,3,figsize=(12,4.1),sharey=True); st=np.arange(3.04,3.62,.1); rows=[]
for a,(n,t,c) in zip(ax,P):
    D=json.load(open(f'sxb/{n}.json')); S=[flat([r[k] for r in D['rows'] if r[k]]) for k in range(len(D['C']))]; q=S[0]; B=[s for s in S[1:] if s is not None]; X=[];Y=[];E=[]
    for lo in st:
        i=(q[:,0]>=lo)&(q[:,0]<lo+.1); e=[s[(s[:,0]>=lo)&(s[:,0]<lo+.1),1].mean() for s in B if ((s[:,0]>=lo)&(s[:,0]<lo+.1)).any()]
        if i.any() and len(e)>5: X.append(lo+.05);Y.append(q[i,1].mean());E.append(np.std(e)); rows.append(f'{n},{lo+.05:.2f},{Y[-1]:.1f},{E[-1]:.1f},{i.sum()}')
    a.axvspan(3.24,3.34,color='#9aa3ad',alpha=.25,lw=0); a.axhline(0,color='#9aa3ad',lw=1); a.errorbar(X,Y,E,fmt='o-',color=c,lw=2,ms=7,elinewidth=1.2,capsize=0,mec='white',mew=1.2)
    a.set_title(t,fontsize=11.5,loc='left',color='#22272e'); a.set_xlabel('Infrared colour (micron)'); [a.spines[s].set_visible(False) for s in ('top','right')]; a.tick_params(colors='#57606a')
ax[0].set_ylabel('Extra light over the even glow\n(thousandths of MJy/sr)'); ax[0].text(3.232,ax[0].get_ylim()[1]*.97,'soot band',ha='right',va='top',fontsize=10,color='#57606a')
fig.tight_layout(); fig.savefig('soot.png',dpi=170,facecolor='white'); open('soot.csv','w').write('place,wavelength_micron,extra_light_kJy_per_sr,scatter_of_empty_circles,pictures\n'+'\n'.join(rows)+'\n')
