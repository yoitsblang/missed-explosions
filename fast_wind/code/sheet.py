# blind sheets: for every item the change against speed, once at C IV and once at the partner line. Nobody can see whether the partner distance is the right one.
import sys,json; from w4 import *; import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
def panel(a,it,q,u,lam,e):
    k=it['a']; n=int(WD[it['k']]); d=it['d']; j=np.arange(M); half=70; o=k+n//2
    def seg(c): 
        s=np.arange(c-half,c+half+1); g=(s>=0)&(s<M); y=np.full(len(s),np.nan); y[g]=np.where(u[s[g]],q[s[g]],np.nan); er=np.full(len(s),np.nan); er[g]=np.where(u[s[g]],e[s[g]],np.nan); return y,er
    y1,e1=seg(o); y2,e2=seg(o+it['d']+it.get('sh',0)); x=np.arange(-half,half+1)
    sm=lambda y:np.array([np.nanmean(y[max(i-1,0):i+2]) if np.isfinite(y[max(i-1,0):i+2]).any() else np.nan for i in range(len(y))])
    a.fill_between(x,-e1,e1,color='#257de0',alpha=.15,lw=0); a.plot(x,sm(y1),c='#257de0',lw=1.1); a.fill_between(x,-.8-e2,-.8+e2,color='#f47230',alpha=.15,lw=0); a.plot(x,sm(y2)-.8,c='#f47230',lw=1.1)
    a.axvspan(-n/2,n/2,color='.6',alpha=.25,lw=0); a.axhline(0,c='.7',lw=.5); a.axhline(-.8,c='.7',lw=.5); a.set_ylim(-1.5,.7); a.set_xlim(-half,half); a.set_xticks([]); a.set_yticks([-1.1,-.8,-.5,-.3,0,.3]); a.set_yticklabels(['-.3','0','.3','-.3','0','.3'],fontsize=6); a.set_title(str(it['n']),fontsize=9,pad=2,loc='left')
def draw(items,get,out):
    fig,ax=plt.subplots(6,6,figsize=(21,15)); 
    for a in ax.flat: a.axis('off')
    for a,it in zip(ax.flat,items): a.axis('on'); q,e,u,lam=get(it); panel(a,it,q,u,lam,e)
    plt.tight_layout(pad=.4); plt.savefig(out,dpi=62); plt.close()
