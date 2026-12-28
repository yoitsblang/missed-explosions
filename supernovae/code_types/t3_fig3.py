import json,statistics as st,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
B='F:/Clusters/nova/cls/big/'; U=[t for t in json.load(open(B+'t3table.json')) if not t['not_used_because']]; C={'Ia':'#257de0','II':'#f47230','Ib/c':'#00b894'}; N={'Ia':'type Ia','II':'type II','Ib/c':'type Ib or Ic'}
plt.rcParams.update({'font.family':'Segoe UI','font.size':11,'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#8a8a92','xtick.color':'#55555c','ytick.color':'#55555c'}); f,(a,b)=plt.subplots(1,2,figsize=(13,5.6),dpi=150,gridspec_kw=dict(width_ratios=[1,1.15]))
a.plot([0,.09],[0,.09],color='#b9b9c0',lw=1.5,zorder=1); n=0
for ty,m in(('Ia','o'),('II','s'),('Ib/c','^')):
    q=[t for t in U if t['type']==ty and t['galaxy_redshift_measured']!='']; n+=len(q); a.scatter([t['galaxy_redshift_measured'] for t in q],[t['redshift_from_supernova'] for t in q],s=46,marker=m,color=C[ty],edgecolor='white',lw=1,label=f"{N[ty]} ({len(q)})",zorder=3)
a.set_xlabel('Redshift of the galaxy, measured by other astronomers'); a.set_ylabel('Redshift from the supernova\'s own coarse spectrum'); a.set_title(f'The distances agree ({n} galaxies)',loc='left',fontsize=13,weight='bold'); a.legend(frameon=False,loc='upper left'); a.set_xlim(0,.09); a.set_ylim(0,.09); a.grid(color='#ececf0',lw=.8); a.set_axisbelow(True)
e=np.arange(-20,-13.4,.5)
for i,ty in enumerate(('Ia','II','Ib/c')):
    M=[t['true_brightness'] for t in U if t['type']==ty]; h,_=np.histogram(M,e); h=h/h.max()*.82; y=2-i
    b.bar(e[:-1]+.25,h,width=.46,bottom=y,color=C[ty],zorder=3); md=st.median(M); b.plot([md,md],[y,y+.9],color='#222228',lw=2,zorder=4); b.text(md+.08 if ty!='Ia' else md+.08,y+.9,f'middle {md:.1f}'.replace('-','−'),va='center',fontsize=10,color='#222228'); b.text(-13.5,y+.35,f'{N[ty]}\n{len(M)} supernovae',ha='right',va='center',color='#33333a')
b.set_yticks([]); b.spines['left'].set_visible(False); b.set_xlim(-20.3,-13.4); b.set_ylim(-.02,3.05); b.set_xlabel('True brightness (absolute magnitude)      ← brighter     fainter →'); b.set_xticks(range(-20,-13)); b.set_xticklabels([f'−{abs(k)}' for k in range(-20,-13)]); b.set_title('And the brightness fits the type',loc='left',fontsize=13,weight='bold')
b.invert_xaxis(); b.invert_xaxis(); f.tight_layout(w_pad=3); f.savefig(B+'register_types.png'); print(n,sum(abs(t['galaxy_redshift_measured']-t['redshift_from_supernova'])<=.01 for t in U if t['galaxy_redshift_measured']!=''))
