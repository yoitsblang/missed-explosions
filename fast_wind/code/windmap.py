# every wind one row, sorted by speed; bright = the light changed there. The slanted lines are carbon, silicon, nitrogen, hydrogen, oxygen of the same winds.
from ions import *; from matplotlib.colors import LinearSegmentedColormap; import matplotlib.font_manager
def rows(mn=6.,lo=.008,hi=.2):
    h=np.load('hits4.npz'); W={}
    for t,m in sorted(zip(h['H'],h['R']),key=lambda x:-abs(x[0][9])):
        c=t[10]; b=beta(c/LN['CIV'])
        if not(1262<c<1536) or abs(t[9])<mn or int(t[0]) in W: continue
        if c<1400 and np.isfinite(m[kS,0,1]) and m[kS,0,1]>3: continue
        if b>.1 and not (np.isfinite(m[0,kN,1]) and m[0,kN,1]>2): 
            if b>.1 and np.isfinite(m[0,kN,1]): continue
        W[int(t[0])]=(t,b)
    T=np.load('joint4.npz')['T']; 
    for t in sorted(T[(T[:,11]==0)&(T[:,10]>.085)&(T[:,4]>=5)],key=lambda t:-t[4]):
        i=int(t[0])
        if i in busy or (i in W and W[i][1]>.08): continue
        W[i]=((t[0],t[1],t[2],t[3],t[4],t[5],t[6],t[7],0,0,0),t[10])
    return W
if __name__=='__main__':
    W=rows(); g0=np.arange(np.log(935),np.log(1600),db/2); A=[];B_=[]
    for i,(t,b) in sorted(W.items(),key=lambda x:x[1][1]):
        n=pos[i]; q,e,u,m,lam=prep(i,Q[n],E_[n],U[n],C[g[n]]); y=np.where(u&(e<.25),-np.sign(t[7])*q*-1,np.nan); y=np.where(u&(e<.25),q*np.sign(t[7]),np.nan); a=np.interp(g0,np.log(lam),y,left=np.nan,right=np.nan); A.append(a); B_.append(b)
    A=np.array(A); B_=np.array(B_); print('rows',len(A)); H1=900; Y=np.linspace(0,1,H1); 
    # rows placed by rank; smoothing over neighbors in speed
    k=max(3,len(A)//110); im=np.array([np.nanmean(A[max(int(r*(len(A)-1))-k,0):int(r*(len(A)-1))+k+1],0) for r in Y]); np.savez('map.npz',im=im,b=np.interp(Y,np.linspace(0,1,len(B_)),B_),g=g0)
    fig=plt.figure(figsize=(15,11),facecolor='#0b0d12'); ax=fig.add_axes([.07,.08,.9,.83]); ax.set_facecolor('#0b0d12'); cm=LinearSegmentedColormap.from_list('w',['#04060a','#0b0d12','#12324f','#1f7fb8','#7fe0d0','#fff2b0','#ffb347']); w=np.exp(g0)
    ax.pcolormesh(w,Y,np.where(np.isfinite(im),im,0),cmap=cm,vmin=-.05,vmax=.24,shading='auto',rasterized=True); ax.set_xlim(940,1590); bb=np.interp(Y,np.linspace(0,1,len(B_)),B_)
    tk=[.01,.02,.03,.04,.05,.06,.07,.08,.1,.12,.15,.18]; ax.set_yticks([np.interp(v,bb,Y) for v in tk]); ax.set_yticklabels([f'{100*v:.0f} %' for v in tk],color='#cfd6e4'); ax.tick_params(colors='#cfd6e4'); plt.savefig('map.png',dpi=70,facecolor=fig.get_facecolor())
