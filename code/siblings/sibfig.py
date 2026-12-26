import json,os,sys,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from PIL import Image
F=json.load(open('sib3.json')); c=6; r=-(-len(F)//c); G,A=plt.subplots(r,c,figsize=(3.05*c,3.45*r)); [a.axis('off') for a in A.flat]
col=lambda t:'#ff5c5c' if t=='' else '#ffea00'
for a,f in zip(A.flat,F):
    e=f['e']; w=f['w']; p=f'fampic/{e["n"]}.png'
    if os.path.exists(p): a.imshow(Image.open(p))
    k=w/320; X=lambda ra,de:(159.5-(ra-f['cen'][0])*np.cos(np.radians(f['cen'][1]))*3600/k,159.5-(de-f['cen'][1])*3600/k)
    a.plot(*X(e['ra'],e['dec']),'o',mfc='none',mec='#00e5ff',ms=13,mew=1.6)
    for q in f['P']: a.plot(*X(q['ra'],q['dec']),'s',mfc='none',mec='#ffea00',ms=11,mew=1.4)
    a.plot([12,12+10/k],[306,306],'w-',lw=2); a.text(12,298,'10″',color='w',fontsize=8)
    a.set_xlim(0,320); a.set_ylim(320,0); a.set_title(f"{e['n']}  {e['date'][:4]}\n"+', '.join(q['n']+(' ('+q['type'].replace('SN ','').replace(' P','P')+')' if q['type'] else '') for q in f['P'][:2])+(' +1' if len(f['P'])>2 else ''),fontsize=9.5)
plt.tight_layout(pad=.4); plt.savefig(sys.argv[1],dpi=int(sys.argv[2]),pil_kwargs=dict(quality=88)); print(len(F))
