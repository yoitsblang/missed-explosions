# full ZTF light curves (data release through SNAD) of the core flashes with soft X-rays -> out/flashes.jpg, out/flashes.csv, flash2.json
import json,csv,os,numpy as np,datetime as D,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from snad import cone
import scan1
W=[('AT 2019swl',87.60555,-23.48621,58600,59250,(58690,59100)),('J0415',63.8196,-19.48852,58900,59560,(59060,59300)),('J0930',142.67158,-14.63859,58900,59560,(59130,59310)),('J0727',111.80200,18.36721,58600,59250,(58774,58960)),('AT 2019gvt',142.40824,38.4004,58500,59150,(58600,58760)),('AT 2020yaf',141.9842,39.1630,59000,59650,(59120,59330))]
F='flash2_raw.json'; R=json.load(open(F)) if os.path.exists(F) else {}
for n,a,d,*_ in W:
    if n not in R or 'err' in R[n]: R[n]=cone(a,d,1.5); json.dump(R,open(F,'w'))
day=lambda m:(D.date(1858,11,17)+D.timedelta(days=int(m))).isoformat(); mj=lambda s:(D.date.fromisoformat(s)-D.date(1858,11,17)).days
fig,A=plt.subplots(3,2,figsize=(11,10)); rows=[]; J={}
for ax,(n,a,d,x0,x1,(e0,e1)) in zip(A.flat,W):
    J[n]={}
    for f,c in (('zg','#1a7f37'),('zr','#c0392b')):
        P=[]
        for o,v in R[n].items():
            if not isinstance(v,dict) or v['meta']['filter']!=f: continue
            p=np.array([(x['mjd'],x['mag'],x['magerr']) for x in v['lc'] if x.get('catflags',0)==0])
            if len(p)<12: continue
            q=(p[:,0]<e0-10)|(p[:,0]>e1+30)
            if q.sum()<8: continue
            b=np.median(p[q,1]); F0=10**(-.4*(b-23.9)); fl=10**(-.4*(p[:,1]-23.9)); P+=[(t,y-F0,.921*e*y,b) for t,y,e in zip(p[:,0],fl,p[:,2])]
        P=np.array(sorted(P)); B=[]; k=0
        # 8-day bins of nightly medians
        nt=np.floor(P[:,0]); N=np.array([(t,np.median(P[nt==t,1]),np.median(P[nt==t,2])/np.sqrt((nt==t).sum())) for t in np.unique(nt)]); q=(N[:,0]<e0-10)|(N[:,0]>e1+30); sc=1.4826*np.median(abs(N[q,1]))
        for t in np.arange(x0,x1,8):
            w=N[(N[:,0]>=t)&(N[:,0]<t+8)]
            if len(w): e=max(sc,np.median(w[:,2]))/np.sqrt(len(w)); B.append((w[:,0].mean(),np.median(w[:,1]),e,len(w))); rows.append((n,f[1],'%.0f'%w[:,0].mean(),day(w[:,0].mean()),'%.1f'%np.median(w[:,1]),'%.1f'%e,len(w)))
        B=np.array(B); ax.errorbar(B[:,0],B[:,1],B[:,2],fmt='o',ms=4.5,color=c,lw=1,label='green light' if f=='zg' else 'red light')
        I=B[(B[:,0]>=e0)&(B[:,0]<=e1)]; pk=I[I[:,1].argmax()]; J[n][f]=dict(base=round(float(np.median(P[:,3])),2),noise=round(float(sc),1),peak=round(float(pk[1]),1),peak_e=round(float(pk[2]),1),day=day(pk[0]),mag=round(23.9-2.5*np.log10(pk[1]),2),first=day(I[I[:,1]>2.5*I[:,2]][0,0]),last=day(I[I[:,1]>2.5*I[:,2]][-1,0]),bins=[(day(t),round(float(y),1),round(float(e),1)) for t,y,e,_ in I])
    ax.axhline(0,color='#888',lw=.8); s1=mj(scan1.scan(a,d)[0]); J[n]['scan1']=day(s1)
    for i in range(3):
        t=s1+i*182.6
        if x0<t<x1: ax.axvline(t,color='#7d3cc0',lw=1.6,ls='-' if i==0 else '--'); ax.text(t+6,.93,f'scan {i+1}',color='#7d3cc0',transform=ax.get_xaxis_transform(),fontsize=9)
    if n=='J0415': ax.axvline(59284.6,color='#d68910',lw=1.6,ls=':'); ax.text(59290,.83,'Swift',color='#d68910',transform=ax.get_xaxis_transform(),fontsize=9)
    T=[D.date(y,m,1) for y in range(2018,2023) for m in (1,4,7,10)]; T=[t for t in T if x0<=mj(t.isoformat())<=x1]; ax.set_xticks([mj(t.isoformat()) for t in T],[t.strftime('%b %Y') for t in T],fontsize=8.5); ax.set_xlim(x0,x1); ax.set_title(n,fontsize=12.5,loc='left',weight='bold'); ax.grid(alpha=.25); ax.spines[['top','right']].set_visible(False)
A[0,0].legend(fontsize=9,loc='upper right',bbox_to_anchor=(1,.8)); [ax.set_ylabel('extra light (µJy)',fontsize=9.5) for ax in A[:,0]]
plt.tight_layout(); plt.savefig('out/flashes.jpg',dpi=95,pil_kwargs=dict(quality=88)); json.dump(J,open('flash2.json','w'),indent=0)
w=csv.writer(open('out/flashes.csv','w',newline='')); w.writerow(('object','filter','mjd','date','extra_light_microjansky','error','nights')); w.writerows(rows)
for n in J: print(n,J[n]['scan1'],{f:{k:v for k,v in J[n][f].items() if k!='bins'} for f in ('zg','zr')}); print('    g',J[n]['zg']['bins'])
