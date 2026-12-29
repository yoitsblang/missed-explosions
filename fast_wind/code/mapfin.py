# final wind map: below 10 % of light speed winds chosen by carbon alone, above only winds that passed the blind reading. mapfin.py out.png
import sys; OUT=sys.argv[1]; sys.argv=['x','5','6']
from windmap import *; import matplotlib.patheffects as pe
W={i:v for i,v in rows(6.).items() if v[1]<.1}; n1=len(W)
for s in sorted(json.load(open('sure.json')),key=lambda s:s['score']):
    T0=T[(T[:,0]==s['i'])&(T[:,11]==0)&(abs(T[:,10]-s['b'])<.003)]; t=T0[np.argmax(T0[:,4])]; W[(s['i'],round(s['b'],3))]=((t[0],t[1],t[2],t[3],t[4],t[5],t[6],t[7],0,0,0),t[10])
g0=np.arange(np.log(938),np.log(1600),db/2); A=[];B_=[]
for k_,(t,b) in sorted(W.items(),key=lambda x:x[1][1]):
    n=pos[int(t[0])]; q,e,u,m,lam=prep(int(t[0]),Q[n],E_[n],U[n],C[g[n]]); y=np.where(u&(e<.25),q*np.sign(t[7]),np.nan); A.append(np.interp(g0,np.log(lam),y,left=np.nan,right=np.nan)); B_.append(b)
A=np.array(A); B_=np.array(B_); nW=len(A); H1=1100; print('below 10 %',n1,'above',nW-n1); lo=.016; hi=np.sort(B_)[-6]; Yb=np.linspace(lo,hi,H1); im=np.full((H1,len(g0)),np.nan); used=[]
for h,b in enumerate(Yb):
    k=np.argsort(abs(B_-b))[:max(12,nW//60)]; k=k[abs(B_[k]-b)<.012]; used.append(len(k))
    if len(k)<4: continue
    S_=np.array([np.interp(g0,g0-np.arctanh(b)+np.arctanh(B_[j]),A[j],left=np.nan,right=np.nan) for j in k]); c=np.isfinite(S_).sum(0); im[h]=np.where(c>=4,np.nanmean(S_,0),np.nan)
print('winds per row',min(used),max(used),'top',hi); np.savez('mapfin.npz',im=im.astype('f4'),Yb=Yb,g0=g0,B=B_)
cm=LinearSegmentedColormap.from_list('w',['#05070b','#0b0d12','#11304d','#1f7fb8','#7fe0d0','#fff2b0','#ffb347','#ff8a3c']); w=np.exp(g0); fig=plt.figure(figsize=(15,12.5),facecolor='#0b0d12'); ax=fig.add_axes([.085,.085,.89,.775]); ax.set_facecolor('#0b0d12')
ax.pcolormesh(w,Yb*100,np.where(np.isfinite(im),im,-.05),cmap=cm,vmin=-.04,vmax=.27,shading='auto',rasterized=True); ax.set_xlim(940,1592); ax.set_ylim(lo*100,hi*100)
F='#e8ecf4'; ax.tick_params(colors='#aeb7c7',labelsize=13); [s.set_color('#2a3242') for s in ax.spines.values()]; tk=[v for v in range(2,20,2) if v<hi*100]; ax.set_yticks(tk); ax.set_yticklabels([f'{v} %' for v in tk]); ax.set_ylabel('speed of the wind, as a share of the speed of light',color=F,fontsize=15); ax.set_xlabel('color of the light at the quasar, in ångström (ultraviolet)',color=F,fontsize=15)
def lab(nm,l,b,dx,ha): x=l*np.exp(-np.arctanh(b)); ax.text(x+dx,b*100,nm,color='#ffffff',fontsize=18,ha=ha,va='center',weight='bold',path_effects=[pe.withStroke(linewidth=4,foreground='#0b0d12')])
lab('carbon',1549.06,.05,16,'left'); lab('silicon',1396.76,.05,16,'left'); lab('nitrogen',1240.15,.05,18,'left'); lab('oxygen',1033.8,.05,18,'left')
fig.text(.085,.952,f'{nW:,} winds of giant black holes',color='#ffffff',fontsize=29,weight='bold'); fig.text(.085,.898,'Each row blends a dozen or more quasars whose winds blow at that speed. Bright means this light changed between two visits years apart.\nThe hydrogen clouds between us and a quasar do not change, so they cancel out. What stays is the wind itself.',color='#c4ccda',fontsize=14,va='center')
fig.text(.085,.018,'Data: DESI DR1 and Sloan Digital Sky Survey (SPARCL, NOIRLab). Analysis: Claude (AI) for Brandon Lang. Not peer reviewed.',color='#8b96a8',fontsize=11.5)
plt.savefig(OUT,dpi=110,facecolor=fig.get_facecolor()); print(nW,OUT)
