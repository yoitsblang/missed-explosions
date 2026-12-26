import json,math,csv,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from PIL import Image
P='F:/Clusters/nova/holes/'; OUT='../../slow_lights/'; U={u['oid']:u for u in json.load(open(P+'sel.json'))}
A=[('ZTF19abdcamt','380859733963701632',[2017.645,2017.996,2018.082,2019.62,2019.952,2020.026]),('ZTF19abydehy','113685108562151168',[2017.705,2018.08,2018.214,2019.52,2019.617,2019.986]),('ZTF20aboekxt','2447345796318815616',[2017.913,2017.99,2018.049,2018.424,2019.959])]
plt.rcParams.update({'font.size':11,'font.family':'DejaVu Sans'}); F,X=plt.subplots(3,2,figsize=(13,10.5),gridspec_kw=dict(width_ratios=[4.2,1])); C={'zg':'#2a9d50','zr':'#d1495b','zi':'#8a6d3b'}; N={'zg':'green light','zr':'red light','zi':'infrared (ZTF)'}; rows=[]
for (o,g,no),(a,b) in zip(A,X):
    u=U[o]; T={k:[] for k in C}
    for z,q in json.load(open(P+f'sl/{o}.json')).items():
        if math.hypot((q['ra']-u['ra'])*math.cos(math.radians(u['dec'])),q['dec']-u['dec'])*3600>.9 or len(q['lc'])<20: continue
        L=np.array(sorted(q['lc'])); f=3631e6*10**(-.4*L[:,1]); t=(L[:,0]-58119)/365.25+2018; l=t>2020.9
        if l.sum()<10: continue
        f0=np.median(f[l]); s=1.48*np.median(abs(f[l]-f0)); T[q['f']]+=[(x,y-f0,s) for x,y in zip(t,f)]
        rows+=[(o,round(float(m),4),q['f'][1],round(float(v),3),round(float(y-f0),1),round(float(s),1)) for (m,v),y in zip(L[:,:2],f)]
    for k,v in T.items():
        if len(v)<10: continue
        v=np.array(sorted(v)); j=np.round((v[:,0]-2018)*365.25/8); W=np.array([(v[j==i,0].mean(),np.median(v[j==i,1]),1.25*np.median(v[j==i,2])/(j==i).sum()**.5) for i in np.unique(j)]); W=W[W[:,2]<12]; a.errorbar(W[:,0],W[:,1],W[:,2],fmt='o',ms=3.2,lw=.8,color=C[k],label=N[k],alpha=.9)
    G=[]
    for r in csv.DictReader(open(P+f'gep/{g}.csv')):
        try: G.append(((float(r['g_obs_time'])+55197-58119)/365.25+2018,3631e6*10**(-.4*(float(r['g_mag'])+.12))))
        except ValueError: pass
    top=a.get_ylim()[1]; a.axhline(0,color='#888',lw=.7); a.set_xlim(2017.6,2022); a.set_ylim(-9,62 if o!='ZTF19abydehy' else 45); y0=a.get_ylim()[1]*.93
    a.plot([x for x,_ in G],[y0]*len(G),'|',ms=11,mew=1.6,color='#222'); a.plot(no,[y0]*len(no),'x',ms=6,color='#999'); a.set_title(o,loc='left',fontweight='bold'); a.set_ylabel('extra light (microjansky)'); [a.spines[s].set_visible(False) for s in('top','right')]; a.set_xticks([2018,2019,2020,2021,2022])
    im=Image.open(P+f'pic/{o}.jpg'); w=im.size[0]; b.imshow(im); b.plot([w/2-20,w/2-7],[w/2]*2,'w-',lw=1.3); b.plot([w/2]*2,[w/2-20,w/2-7],'w-',lw=1.3); b.axis('off')
X[0][0].legend(loc='upper right',bbox_to_anchor=(1,.88),frameon=False,fontsize=10); plt.tight_layout(); plt.savefig(OUT+'light_curves.jpg',dpi=95,pil_kwargs=dict(quality=88))
w=csv.writer(open(OUT+'measurements.csv','w',newline='')); w.writerow(('ztf_object','mjd','filter','magnitude_with_galaxy','extra_light_microjansky','error_microjansky')); w.writerows(rows); print(len(rows))
