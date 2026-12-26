# visible light, infrared light and picture of the candidates.   sheet1.py OUT.jpg list.json
import sys,json,os,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from PIL import Image; import ser; from irs import ir
L=json.load(open(sys.argv[2])); IR=any(x.get('ir') for x in L); plt.rcParams.update({'font.size':10.5,'font.family':'DejaVu Sans'}); yr=lambda t:2018+(np.asarray(t)-58119)/365.25
hr=[]; rows=[]
for x in L:
    rows.append((x,'v')); hr.append(1.25)
    if x.get('ir'): rows.append((x,'i')); hr.append(.8)
F=plt.figure(figsize=(12.5,sum(1.5*h+.42 for h in hr))); G=F.add_gridspec(len(rows),2,height_ratios=hr,width_ratios=[6.2,1],hspace=.5 if IR else .42,wspace=.02); first=fi=True; x0=2014 if IR else 2018
for k,(x,w) in enumerate(rows):
    a=F.add_subplot(G[k,0]); o=x['o']; [a.spines[s].set_visible(False) for s in('top','right')]; a.set_xlim(x0,2026); a.set_xticks(range(x0,2027)); a.tick_params(labelbottom=not(w=='v' and x.get('ir'))); a.axhline(0,color='#888',lw=.7)
    if w=='v':
        R,_=ser.get(o,x.get('step',10)); mx=1
        for f,c,nm in(('r','#d1495b','red light'),('g','#2a9d50','green light')):
            if f not in R: continue
            v=R[f]; lim=max(3,np.percentile(v[:,2],75)*1.5); v=v[v[:,2]<lim]; a.errorbar(yr(v[:,0]),v[:,1],v[:,2],fmt='o',ms=3,lw=.8,color=c,alpha=.9,label=nm); mx=max(mx,np.percentile(v[:,1],99.7))
        a.set_ylim(-.2*mx,1.2*mx); a.set_ylabel('visible\n(µJy)'); a.set_title(f"{o}   {x['cap']}",loc='left',fontsize=11,fontweight='bold')
        if first: a.legend(frameon=False,fontsize=10,loc='upper left',ncol=2); first=False
        X=x.get('xr') or []; X=X if isinstance(X,list) else [X]
        for q in X: a.axvline(yr(q),color='#3b5bdb',lw=1.2,ls='--')
        if X: a.text(yr(X[-1])+.06,1.02*mx,x.get('xl','X-rays seen'),color='#3b5bdb',fontsize=10)
        b=F.add_subplot(G[k,1]); b.axis('off'); p=ser.P+f'pic/{o}.jpg'
        if os.path.exists(p): im=Image.open(p); s=im.size[0]; im=im.crop((s//4,s//4,3*s//4,3*s//4)).resize((300,300)); b.imshow(im); b.plot([105,135],[150,150],'w-',lw=1.3); b.plot([150,150],[105,135],'w-',lw=1.3)
        else: print('no picture',o)
    else:
        v=ir(o); q=v[:,0]<x.get('pre',58300)
        for j,c,nm in((1,'#e0913a','infrared 3.4 µm'),(3,'#7b3f9e','infrared 4.6 µm')): a.errorbar(yr(v[:,0]),(v[:,j]-(x['base'][j//2] if x.get('base') else np.median(v[q,j])))/1000,v[:,j+1]/1000,fmt='o-',ms=4.5,lw=1,color=c,label=nm)
        a.set_ylabel('infrared\n(mJy)')
        if fi: a.legend(frameon=False,fontsize=10,loc='upper left',ncol=2); fi=False
plt.savefig(sys.argv[1],dpi=88,bbox_inches='tight',pil_kwargs=dict(quality=87))
