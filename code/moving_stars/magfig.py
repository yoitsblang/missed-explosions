import json,sys,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
O=[o for o in json.load(open('ghosts2.json')) if o['pm']>=.5 and o['dm']==o['dm']]; G,a=plt.subplots(figsize=(8.2,7.4)); a.plot([8,23],[8,23],'-',color='#888',lw=1.2,label='exactly as bright as the star')
F={'AT 2020fx','AT 2021cub','AT 2023rbs'}
for n,c,s in(('ZTF','#0077b6','o'),('MASTER','#e07a00','^'),('others','#6a994e','s')):
    p=[o for o in O if (n if o['grp'] in('ZTF','MASTER') else 'x')==(o['grp'] if n!='others' else 'x') and o['tns'] not in F]
    a.plot([o['star'] for o in p],[float(o['mag']) for o in p],s,color=c,ms=7,alpha=.75,mec='w',mew=.6,label=f'{n} ({len(p)})')
p=[o for o in O if o['tns'] in F]; a.plot([o['star'] for o in p],[float(o['mag']) for o in p],'*',color='#d62839',ms=15,label='much brighter: real flares (3)')
for o in p: a.annotate(o['tns'],(o['star'],float(o['mag'])),xytext=(9,-4),textcoords='offset points',ha='left',fontsize=10)
a.set_xlabel('brightness of the fast star (magnitude, from Gaia)',fontsize=11.5); a.set_ylabel('brightness of the "new light" in the register',fontsize=11.5); a.set_xlim(8,23); a.set_ylim(8,22); a.grid(alpha=.25); a.legend(frameon=False,fontsize=10.5,loc='upper left'); a.spines[['top','right']].set_visible(False); plt.tight_layout(); plt.savefig(sys.argv[1],dpi=95); print(len(O))
