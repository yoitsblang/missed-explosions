import json,numpy as np,datetime as dt,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, matplotlib.dates as md
from PIL import Image
from v2 import lc,G
O='../../'; plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False})
D=lambda m:dt.datetime(1858,11,17)+dt.timedelta(float(m)); A,B='#1d4ed8','#c2410c'
N=json.load(open('near.json')); ps={}
for o in N: ps[o['a'][0]]=o['a'][2:4]; ps[o['b'][0]]=o['b'][2:4]; 
f,ax=plt.subplots(2,3,figsize=(13.5,8.4),height_ratios=[1.12,1])
for j,(a,b,ti,k) in enumerate((('SN 2026bzj','SN 2026bzn','found on the same exposure',0),('SN 2025ewa','SN 2025gzd','17 days apart',1),('SN 2026lba','AT 2026pqx','two months apart',2))):
    im=Image.open(f"pic/{a}_{b}.png".replace(' ','')).convert('RGB');n=np.asarray(im);s=min(n.shape[:2]);x=ax[0,j];near=[o for o in N if o['a'][0]==a and o['b'][0]==b][0];w=max(36,min(240,3.2*near['s']+20))
    sz=360 if n.shape[0]>=360 else s; n=n[:360,:360]; x.imshow(n,extent=(w/2,-w/2,-w/2,w/2)); r0=(ps[a][0]+ps[b][0])/2;d0=(ps[a][1]+ps[b][1])/2
    for q,c in((a,A),(b,B)):
        X=(ps[q][0]-r0)*np.cos(np.radians(d0))*3600;Y=(ps[q][1]-d0)*3600;x.add_patch(plt.Circle((X,Y),w*.022,fill=False,ec='w',lw=3.2));x.add_patch(plt.Circle((X,Y),w*.022,fill=False,ec=c,lw=1.6)); sg=1 if Y>=(ps[a][1]+ps[b][1]-2*d0)*1800 and (q==a)==(ps[a][1]>ps[b][1]) else -1
        x.annotate(q,(X,Y),xytext=(0,13*sg if sg>0 else -22),textcoords='offset points',color='w',ha='center',fontsize=9.5,fontweight='bold')
    x.set_xticks([]);x.set_yticks([]);[sp.set_visible(False) for sp in x.spines.values()];x.set_title(f'{a} and {b[3:]}: {ti}',fontsize=10.5,loc='left'); L=10 if w>60 else 5; x.plot([w*.45,w*.45-L],[-w*.45]*2,color='w',lw=2);x.text(w*.45-L/2,-w*.43,f'{L}″',color='w',ha='center',va='bottom',fontsize=9)
    y=ax[1,j]
    for q,c in((a,A),(b,B)):
        z=lc(q)
        for bn,mk in((1,'o'),(2,'s')):
            v=z[bn]
            if len(v): y.errorbar([D(t) for t in v[:,0]],v[:,1],v[:,2],fmt=mk,color=c,mfc=c if bn==1 else 'w',ms=5,lw=.8,label=f"{q}, {'green' if bn==1 else 'red'} light")
    y.invert_yaxis();lo,hi=y.get_ylim();y.set_ylim(lo+.05,hi-.45 if j else hi-.12);y.legend(frameon=False,fontsize=8,ncol=1 if j else 2,loc='upper right');y.xaxis.set_major_locator((md.DayLocator(interval=2),md.MonthLocator(),md.MonthLocator())[j]);y.xaxis.set_major_formatter(md.DateFormatter('%d %b %Y' if j<1 else '%d %b %Y' if j==1 else '%b %Y'));y.margins(x=.09);y.set_ylabel('magnitude (up = brighter)' if j==0 else '')
plt.tight_layout();plt.savefig(O+'pairs.png',dpi=125);im=Image.open(O+'pairs.png');im.convert('RGB').save('../sibs/pairs_prev.png')
