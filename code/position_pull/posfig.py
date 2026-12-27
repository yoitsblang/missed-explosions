import json,csv,math,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from matplotlib.patches import Rectangle
B=json.load(open('qbins.json')); K=json.load(open('qmap.json')); C=json.load(open('abins.json')); R=list(csv.DictReader(open('quadmap.csv'))); r0=np.mean([float(r['ra']) for r in R]); P={(int(r['ccdid'])-1)*4+int(r['qid'])-1:((float(r['ra'])-r0)*math.cos(math.radians(float(r['dec']))),float(r['dec'])-26.15) for r in R}
import sys; O=sys.argv[1]
F,ax=plt.subplots(1,2,figsize=(13.6,6.9)); 
for a,ep,t in zip(ax,('before','after'),('Before the camera change (2018 to Nov 2019)','After it (Nov 2019 until today)')):
    for q,(x,y) in P.items():
        k=K.get(f'{ep}{q}up'); v=k['e'] if k else 0; ok=k and k['quasars']>=6
        a.add_patch(Rectangle((x-.43,y-.43),.86,.86,fc=plt.cm.RdBu(.5+.5*np.clip(v/.6,-1,1)) if ok else '#dddddd',ec='#888',lw=.6))
        if ok:
            dk=abs(v)>.33; a.text(x,y-.27,f'{abs(v):.1f}' if abs(v)>=.05 else '0',ha='center',va='center',fontsize=9,color='w' if dk else '#222')
            if abs(v)>=.08: a.annotate('',(x+np.sign(v)*(.08+(.05+.4*min(abs(v),.6))),y+.05),(x-np.sign(v)*(.08+(.05+.4*min(abs(v),.6))),y+.05),arrowprops=dict(arrowstyle='-|>',color='w' if dk else '#222',lw=1.6))
    for i in range(16):
        c=[P[i*4+j] for j in range(4)]; mx=np.mean([p[0] for p in c]); my=np.mean([p[1] for p in c]); a.add_patch(Rectangle((mx-.88,my-.88),1.76,1.76,fc='none',ec='k',lw=1.5)); a.text(mx+.84,my+.79,str(i+1),fontsize=7.5,ha='left',va='top',color='#555')
    a.set_xlim(4.0,-4.0); a.set_ylim(-4.15,3.95); a.set_aspect('equal'); a.axis('off'); a.set_title(t,fontsize=12); a.text(3.55,-4.05,'← east',fontsize=9,color='#555'); a.text(-3.55,-4.05,'west →',fontsize=9,color='#555',ha='right')
F.text(.5,.02,'The 64 quarters of the ZTF camera (16 chips, small number = chip). Arrow and number: how far, in arcseconds, a brightening of a galaxy core\nis placed beside the core, when the extra light is 1.5 to 6 times fainter than the core itself. 0 = less than 0.05. Grey: too few cores to say.',ha='center',fontsize=9.5,color='#333')
plt.subplots_adjust(left=.01,right=.99,top=.94,bottom=.09,wspace=.02); plt.savefig(f'{O}/map.png',dpi=110); plt.close()
W=[21,22]; G=[q for q in range(64) if abs(K.get(f'after{q}up',{}).get('e',1))<.08]
F,ax=plt.subplots(1,3,figsize=(13.6,4.8),sharex=True,sharey=True)
for a,Q,t in zip(ax,([21,22],[20,23],G),('Chip 6, west half','Chip 6, east half',f'{len(G)} good quarters')):
    b=[v for q in Q for v in B.get(str(q),[]) if v[0]>58818 and 1<v[4]<4]; 
    if len(b)>2500: b=[b[i] for i in np.random.default_rng(1).choice(len(b),2500,replace=False)]
    for s,c,l in((1,'#d1495b','brighter than usual'),(-1,'#2b6cb0','fainter than usual')): z=[v for v in b if v[5]==s]; a.plot([v[2] for v in z],[v[3] for v in z],'.',color=c,ms=3,alpha=.45,label=l)
    a.set_title(t,fontsize=11); a.axhline(0,color='#999',lw=.6); a.axvline(0,color='#999',lw=.6); a.set_aspect('equal'); a.set_xlim(2.2,-2.2); a.set_ylim(-2.2,2.2); a.set_xlabel('east  ←   arcseconds   →  west')
ax[0].legend(fontsize=8,loc='upper left',markerscale=3); ax[0].set_ylabel('north-south (arcseconds)'); plt.tight_layout(); plt.savefig(f'{O}/quasars.png',dpi=110)
print(len(G))
