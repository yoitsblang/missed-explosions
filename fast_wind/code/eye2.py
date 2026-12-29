# one quasar, four visits. left: the light itself around the carbon gap; right: nitrogen, each visit divided by the one of 2021. eye2.py out.png
import sys; OUT=sys.argv[1]; sys.argv=['x']
from w4 import *; import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
i=661; z=DD['Z'][i]; a=np.load('sp/000500.npz'); k=np.where(a['I']==i)[0][0]; S4={2012:(a['sf'][k],a['sv'][k]),2021:(a['df'][k],a['dv'][k])}; e=np.load('ep3.npz')
for j,q in enumerate(e['k']):
    if q[0]==i and abs(q[2]-55984)>5: S4[{53818:2006,57806:2017}[int(q[2])]]=(e['f'][j],e['v'][j])
bet=lambda lam,l:100*((lambda r:(1-r*r)/(1+r*r))(lam/l)); lamf=np.exp(LB)/(1+z)
def one(y): f,v=S4[y]; f,v=f[:M*NB].reshape(M,NB),v[:M*NB].reshape(M,NB); s=v.sum(1); g=(f*v).sum(1)/np.maximum(s,1e-30); return g,1/np.sqrt(np.maximum(s,1e-30))
def rat(y):
    r=ratio(*S4[2021],*S4[y]); q,e_,u,m,lam=flat(*r[:3],z); q,e_,u,m,lam=prep(i,q.astype('f4'),np.where(u,e_,9e9).astype('f4'),u,np.zeros(M)); return np.where(u,np.exp(q),np.nan),np.where(u,e_,np.nan),lam
col={2006:'#9aa7bd',2012:'#ff8a3c',2017:'#ff8a3c',2021:'#7fe0d0'}; fig,ax=plt.subplots(4,2,figsize=(14,11.2),facecolor='#0b0d12',sharex=True)
for r,y in enumerate((2006,2012,2017,2021)):
    g,s=one(y); b=bet(lamf,1549.06); fr=((b>14.2)&(b<16.4))|((b>18.6)&(b<20.5)); p=np.polyfit(b[fr],g[fr],1); c=np.polyval(p,b); Rn,En,lam=rat(y) if y!=2021 else (None,None,lamf); bn=bet(lam,1240.15)
    for x,bb,R_,E_ in ((ax[r,0],b,g/c,s/c),(ax[r,1],bn,Rn,En)):
        x.set_facecolor('#0b0d12'); x.axvspan(17.0,18.1,color='#1a2536'); x.axhline(1,c='#2a3242',lw=1); [q.set_color('#2a3242') for q in x.spines.values()]; x.tick_params(colors='#aeb7c7',labelsize=13); x.set_ylim(.42,1.35); x.set_xlim(14.2,20.6); x.set_yticks([.6,.8,1,1.2]); x.set_yticklabels(['60 %','80 %','100 %','120 %'])
        if R_ is None: x.text(17.4,1.13,'2021 is the comparison',color='#8b96a8',fontsize=13,ha='center'); continue
        w=(bb>14)&(bb<20.8); x.fill_between(bb[w],(R_-E_)[w],(R_+E_)[w],color=col[y],alpha=.25,step='mid',lw=0); x.step(bb[w],R_[w],where='mid',color=col[y],lw=2)
        q=(bb>17.25)&(bb<17.95); print(y,'C' if x is ax[r,0] else 'N','depth in the gap %.3f +- %.3f'%(1-np.nanmean(R_[q]),np.sqrt(np.nansum(E_[q]**2))/q.sum()))
    ax[r,0].text(.02,.08,str(y),transform=ax[r,0].transAxes,color=col[y],fontsize=20,weight='bold')
ax[0,0].set_title('carbon: the light itself',color='#ffffff',fontsize=17,weight='bold'); ax[0,1].set_title('nitrogen: compared with 2021',color='#ffffff',fontsize=17,weight='bold')
for x in ax[3]: x.set_xlabel('speed of the wind, % of the speed of light',color='#e8ecf4',fontsize=14)
plt.tight_layout(rect=(.02,.035,1,.895)); fig.text(.03,.952,'A wind at 17.5 % of the speed of light comes and goes',color='#ffffff',fontsize=25,weight='bold'); fig.text(.03,.915,'Quasar J0918+1502, four visits. The dip is light that the wind swallows on its way to us. Both elements show it at the same speed.',color='#c4ccda',fontsize=13.5)
fig.text(.03,.012,'Data: SDSS, BOSS, DESI DR1 (SPARCL, NOIRLab). Analysis: Claude (AI) for Brandon Lang. Not peer reviewed.',color='#8b96a8',fontsize=11.5); plt.savefig(OUT,dpi=100,facecolor=fig.get_facecolor())
