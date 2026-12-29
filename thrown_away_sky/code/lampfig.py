# street lamps in the night sky of Apache Point: high-pressure sodium lines per year -> lamps.png, lamps_per_year.csv
import numpy as np,csv,glob; import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
plt.rcParams['font.family']='Segoe UI'; BG='#0b0d12'; z=np.load('lamps.npz'); M=z['M']; Y=2000+(M-51544)/365.25; A=np.where(Y<2009.75,np.pi*1.5**2,np.pi*1.)
a=(z['Na_4978_83']+z['Na_5683_88'])/A; dark=z['5300_dark_sky']/A<8; print('kept',dark.sum(),'of',len(dark)); M=M[dark]; Y=Y[dark]; a=a[dark]; rng=np.random.default_rng(4); ref=None; rows=[]
nt=np.unique(M); md=np.array([np.median(a[M==t]) for t in nt]); yn=2000+(nt-51544)/365.25
R=np.median(md[(yn>=2010)&(yn<2015)])
for y in range(2000,2027):
    v=md[(yn>=y)&(yn<y+1)]/R*100
    if len(v)<8: continue
    b=[np.median(rng.choice(v,len(v))) for _ in range(1000)]; rows.append((y,len(v),round(np.median(v),1),round(np.percentile(b,16),1),round(np.percentile(b,84),1)))
    print(rows[-1])
w=csv.writer(open('lamps_per_year.csv','w',newline='')); w.writerow(['year','nights','lamp_light_2010_2014_is_100','low','high']); w.writerows(rows)
N=int((np.log(10350)-np.log(3650.))/(1e-4*np.log(10)))+1; L=np.exp(np.log(3650.)+np.arange(N)*1e-4*np.log(10)); i=(L>4900)&(L<6250); s1=[];s2=[]
for f in glob.glob('old/*.npz'):
    q=np.load(f); k=q['k'][:,1]; y=2000+(k-51544)/365.25; j=(y>=2010)&(y<2015)
    if j.any(): s1.append(q['s'][j][:,i])
for f in glob.glob('new/APO_*.npz'):
    m=int(f.split('_')[1])
    if m>=59945: s2.append(np.load(f)['s'][i])
s1=np.concatenate(s1); s2=np.array(s2); print(s1.shape,s2.shape)
def med(s): c=np.nanmedian(s[:,(L[i]>5300)&(L[i]<5400)],1); g=c<np.nanpercentile(c,40); return np.nanmedian(s[g],0),g.sum()
m1,n1=med(s1); m2,n2=med(s2); print(n1,n2)
fig=plt.figure(figsize=(16,8.6),facecolor=BG); fig.text(.05,.92,'A galaxy survey watched the street lamps around it change',color='white',fontsize=25,weight='bold')
fig.text(.05,.873,'Sodium lamps leave their own lines in the night sky. They fade after 2014, when El Paso and Las Cruces, the nearest big cities, began to switch to white LED lamps.',color='#c9d1dc',fontsize=13.2)
ax=fig.add_axes([.05,.13,.45,.66]); ax.set_facecolor(BG); ax.plot(L[i]/10,m1,color='#f0a63a',lw=1.2,label='2010 to 2014'); ax.plot(L[i]/10,m2,color='#6fa8ff',lw=1.2,label='2023 to 2025, some moonlight'); ax.set_xlim(490,625); ax.set_ylim(0,np.nanpercentile(m1,97.5)*1.55)
for x in (498.1,568.6): ax.annotate('',(x,ax.get_ylim()[1]*.80),(x,ax.get_ylim()[1]*.88),arrowprops=dict(arrowstyle='-|>',color='#ffe08a',lw=1.2))
ax.text(498.1,ax.get_ylim()[1]*.89,'sodium lamps',color='#ffe08a',ha='center',va='bottom',fontsize=12); ax.text(568.6,ax.get_ylim()[1]*.89,'sodium lamps',color='#ffe08a',ha='center',va='bottom',fontsize=12,bbox=dict(fc=BG,ec='none',pad=2))
ax.legend(frameon=False,labelcolor='#e8edf4',fontsize=12.5,loc='lower right'); ax.set_xlabel('wavelength (nm)',color='#c9d1dc',fontsize=12.5); ax.set_ylabel('light of the dark night sky',color='#c9d1dc',fontsize=12.5); ax.set_yticks([])
b=fig.add_axes([.57,.13,.40,.66]); b.set_facecolor(BG); r=np.array(rows,float); b.bar(r[:,0],r[:,2],width=.72,color='#f0a63a'); b.vlines(r[:,0],r[:,3],r[:,4],color='#e8edf4',lw=1.3); b.set_xlim(1999.3,2026.8); b.set_ylim(0,150); b.set_ylabel('light of sodium lamps (2010 to 2014 = 100)',color='#c9d1dc',fontsize=12.5); b.grid(axis='y',color='#1d2430',lw=.8); b.set_axisbelow(True)
b.axvspan(2014,2017,color='#6fa8ff',alpha=.13,lw=0); b.text(2015.5,143,'El Paso and Las Cruces\nswap their lamps',color='#a9c8ff',ha='center',va='top',fontsize=12)
for x in (ax,b): x.tick_params(colors='#8a94a3',labelsize=11.5,length=0); [s.set_visible(False) for s in x.spines.values()]
fig.text(.05,.03,'Data: Sloan Digital Sky Survey, sky column of the public spectra, Apache Point Observatory. Each bar is the middle value of all nights of a year, white lines show its uncertainty. Before 2010 another instrument was used (level uncertain by 30 %).\nBrandon Lang with Claude, an AI by Anthropic, 29 December 2026. Not peer reviewed.',color='#8a94a3',fontsize=10.5); fig.savefig('lamps.png',dpi=105,facecolor=BG)
