# second part of the public list: events on smaller galaxies.  ids judged by eye in far_eye.json {id:'ok'|'no host'|'star there'|...} -> small_galaxies.csv, small_galaxies_light_curves.csv, small_*.jpg, table2.md
import sys,json,os,csv,numpy as np,matplotlib; sys.path[:0]=['F:/Clusters/nova/sn']; matplotlib.use('Agg'); import matplotlib.pyplot as plt; import sheet,contextlib,io
src=open('F:/Clusters/nova/sn/pub.py',encoding='utf8').read(); i=src.index('day=lambda'); j=src.index('DR={**'); import datetime; exec(src[i:j])
P='F:/Clusters/nova/sn/'; DR={**{k:v[0] for k,v in json.load(open('F:/Clusters/nova/sn/dr3_fill.json')).items()},**json.load(open('F:/Clusters/nova/sn/dr3_label.json'))}; NOTE=json.load(open('F:/Clusters/nova/sn/notes.json')); D='C:/Users/HP-Omen/Documents/Sky Hunt/missed-explosions/supernovae/'; X={x['id']:x for x in json.load(open(P+'far_ok.json'))}; EY=json.load(open(P+'far_eye.json')); H=json.load(open(P+'farz.json')); N=json.load(open(P+'names.json')); T=json.load(open(P+'tns_hit.json')); BO={'yes':'fades together in both colours','unclear':'too noisy to say','too few points':'too few points'}; OUT=set(json.load(open(P+'out.json'))) if os.path.exists(P+'out.json') else set()
R=[]
for i in sorted([i for i in X if EY.get(i)=='ok' and i not in OUT],key=lambda i:X[i]['pk']):
    x=X[i]; V=np.array(x['V']); k=int(V[:,1].argmin()); g=[r for r in H.get(i,[]) if '| G |' in r and float(r.split('|')[-1])<.3]; host=g[0].split('|')[0].strip() if g else ''; off='%.1f'%(float(g[0].split('|')[-1])*60) if g else ''; r1,r2=hms(x['ra'],x['dec']); o=['%s, %.0f arcsec away, a %s event'%(q[1],q[0],q[3][:4]) for q in T.get(i,[])]
    R.append(dict(name=N.get(i,''),gaia_dr4=i,ra_deg='%.5f'%x['ra'],dec_deg='%.5f'%x['dec'],ra=r1,dec=r2,first_visit=day(V[0,0]),brightest_visit=day(V[k,0]),G_brightest='%.2f'%V[k,1],last_visit=day(V[-1,0]),G_last='%.2f'%V[-1,1],visits=len(V),galaxy=host,arcsec_from_centre=off,redshift='',tns_check='only '+'; '.join(o) if o else 'nothing within 30 arcsec',tns_day='2026-12-25',gaia_automatic_label=x['cl'] or '',gaia_dr3_label_2022=DR.get(i,''),two_colour_test=BO.get(x['both'],''),infrared_glow='not measured',note=NOTE.get(i,'')))
n=max(int(v[1:]) for v in N.values())
for r in R:
    if not r['name']: n+=1; r['name']=N[r['gaia_dr4']]='S%d'%n
json.dump(N,open(P+'names.json','w')); R.sort(key=lambda r:int(r['name'][1:]))
with open(D+'small_galaxies.csv','w',newline='',encoding='utf8') as f: w=csv.DictWriter(f,R[0]); w.writeheader(); w.writerows(R)
with open(D+'small_galaxies_light_curves.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['name','gaia_dr4','date','decimal_year','G','measurements'])
    for r in R: [w.writerow([r['name'],r['gaia_dr4'],day(v[0]),'%.3f'%v[0],'%.2f'%v[1],int(v[2])]) for v in X[r['gaia_dr4']]['V']]
nc=4; plt.rcParams['font.size']=9
for p in range(0,len(R),16):
    Q=R[p:p+16]; nr=-(-len(Q)//nc); f,ax=plt.subplots(nr,nc*2,figsize=(nc*5.2,nr*2.9)); ax=np.atleast_2d(ax)
    for a in ax.ravel(): a.axis('off')
    for k,r in enumerate(Q):
        a,b=ax[k//nc,2*(k%nc)],ax[k//nc,2*(k%nc)+1]; q=sheet.D+r['gaia_dr4']+'.jpg'
        if os.path.exists(q): im=sheet.Image.open(q).convert('RGB'); m=im.width//2; im=im.crop((m-76,m-76,m+76,m+76)); a.imshow(im); a.add_patch(plt.Circle((76,76),7,fill=False,color='#ff5030',lw=2))
        a.set_title(r['name']+'  '+r['galaxy'][:22],fontsize=10,loc='left'); V=np.array(X[r['gaia_dr4']]['V']); b.axis('on'); b.plot((V[:,0]-V[0,0])*365.25,V[:,1],'o-',ms=5,lw=1.3,color='#1f5fbf'); b.invert_yaxis(); b.grid(alpha=.3); b.set_title('days from '+r['first_visit'],fontsize=9); b.set_ylabel('G',labelpad=1); [b.spines[s].set_visible(False) for s in('top','right')]
    plt.tight_layout(); plt.savefig(D+f'small_{p//16+1}.jpg',dpi=80,pil_kwargs=dict(quality=85)); plt.close()
with open(P+'table2.md','w',encoding='utf8') as f:
    f.write('| | Position (J2000) | Galaxy (nearest one in NED, if any) | Brightest visit | Last visit | Gaia DR4 number |\n|---|---|---|---|---|---|\n')
    for r in R: f.write(f"| {r['name']} | {r['ra']} {r['dec']} | {r['galaxy'] or 'not catalogued, see picture'}{', %.0f″ from centre'%float(r['arcsec_from_centre']) if r['arcsec_from_centre'] else ''} | {r['brightest_visit']}, G {r['G_brightest']} | {r['last_visit']}, G {r['G_last']} | {r['gaia_dr4']} |\n")
print(len(R),'small-galaxy events',R[0]['name'],R[-1]['name'])
