import os,sys
for v in('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS'): os.environ[v]='1'
import json; H='DATA/zaudit/'; ids=sys.argv[1:]; Fz=json.load(open(H+('final.json' if os.path.exists(H+'final.json') else 'race_res.json'))); W={r['id']:r for r in Fz.get('wrong',Fz.get('new'))}
os.chdir('DATA/lens'); sys.path.insert(0,'.'); from zq import *; import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
plt.rcParams.update({'font.family':'Segoe UI','font.size':12}); INK='#23262e'; SUB='#6b7280'; fig,ax=plt.subplots(len(ids),1,figsize=(13,2.75*len(ids)),facecolor='white'); fig.subplots_adjust(left=.03,right=.985,top=.965,bottom=.04,hspace=.42)
for a,i in zip(ax,ids):
    r=W[i]; x,f,e,q,b=load(i); k,s=clean(x,f,e,q); x,f,e,q=x[k],f[k],e[k]*s,q[k]; B=cont(x,8); w=1/e; g=np.ones(len(x),bool)
    for _ in range(6): c,*_=np.linalg.lstsq(B[g]*w[g,None],f[g]*w[g],rcond=None); m=B@c; d=(f-m)/e; g=(d<1.6)&(d>-3)
    y=f/np.maximum(m,.25*np.median(m)); ye=e/np.maximum(m,.25*np.median(m)); G=np.exp(np.linspace(np.log(.76),np.log(4.95),260)); v=[]
    for t in G: h=np.exp(-.5*(np.log(x/t)/.009)**2)*(abs(np.log(x/t))<.028)/ye**2; v.append((h*y).sum()/h.sum() if h.sum()>0 else np.nan)
    v=np.array(v); a.fill_between(np.log(G),1,np.where(v>1,v,1),color='#257de0',alpha=.25,lw=0); a.plot(np.log(G),v,color='#257de0',lw=2); top=np.nanmax(v[(G<4.8)]); a.set_ylim(.55,max(1.9,top*1.28)); a.set_xlim(np.log(.76),np.log(4.95)); X=[.8,1,1.5,2,3,4]; a.set_xticks(np.log(X)); a.set_xticklabels(['%g'%u for u in X],color=SUB); a.set_yticks([]); [a.spines[p].set_visible(False) for p in('top','right','left')]; a.spines['bottom'].set_color('#c9ced8'); a.tick_params(length=3,color='#c9ced8')
    for z,c,st in((r['zp'],'#8b919c','--'),(r['za'],'#f47230','-')):
        last=-9
        for nm,l in(('hydrogen',.6565),('helium',1.0833),('oxygen + hydrogen',.4959),('hydrogen',1.8756),('hydrogen',1.2822)):
            u=l*(1+z)
            if not .78<u<4.85: continue
            a.axvline(np.log(u),color=c,lw=1.6 if nm=='hydrogen' and l<.7 else 1.1,ls=st,zorder=0)
            if st=='-' and u<4.5: a.text(np.log(u)+.008,a.get_ylim()[1]*.985,nm,color='#c4500f',fontsize=10.5,va='top')
    a.set_title(f"{r['name']}     published redshift {r['zp']:g}, new {r['za']:.2f}",fontsize=13.5,loc='left',color=INK,weight='semibold',pad=6)
ax[-1].set_xlabel('Colour of the light when it arrives, micrometres',color=SUB); fig.savefig(H+'out/examples.jpg',dpi=100,facecolor='white',pil_kwargs=dict(quality=92))
