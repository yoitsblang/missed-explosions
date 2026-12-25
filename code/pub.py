# builds the public folder supernovae/ from checked events: list.csv, light_curves.csv, sheet pictures, table.md
import sys,json,os,csv,datetime,numpy as np,matplotlib; sys.path[:0]=['F:/Clusters/nova/sn']; matplotlib.use('Agg'); import matplotlib.pyplot as plt; import vis,sheet
from cand import G
D='C:/Users/HP-Omen/Documents/Sky Hunt/missed-explosions/supernovae/'; os.makedirs(D,exist_ok=True)
C=json.load(open('F:/Clusters/nova/sn/checked.json')); T={x['id']:x for x in json.load(open('F:/Clusters/nova/sn/table.json'))}; H=json.load(open('F:/Clusters/nova/sn/hostz.json')); S={k:json.load(open(k)) if os.path.exists(k) else {} for k in['F:/Clusters/nova/sn/names.json','F:/Clusters/nova/sn/z.json','F:/Clusters/nova/sn/notes.json','F:/Clusters/nova/sn/tnsday.json']}; N,Z,NOTE,DAY=S.values()
des={r['designation']:(float(r['ra']),float(r['dec'])) for k in range(6) for r in csv.DictReader(open(f'F:/Clusters/nova/sn/xsc_{k}.csv'))}; dk=list(des); da=np.array([des[k] for k in dk])
extra={'5369457719932938880':(176.03201,-52.21005),'5843625407951388672':(200.26901,-70.75295)}
HOLE={'5752624465498377088','3874866412951321600'}  # S216, S217: proven by missing light in ZTF, ghost2.py
MAN={'1908977280764095232','3721545357613414144',*HOLE,*extra}; OUT=set(json.load(open('F:/Clusters/nova/sn/out.json'))) if os.path.exists('F:/Clusters/nova/sn/out.json') else set()
day=lambda y:(datetime.datetime(2010,1,1)+datetime.timedelta(days=(y-2010)*365.25)).strftime('%Y-%m-%d')
def hms(a,d):
    h=a/15; s='-' if d<0 else '+'; d=abs(d); q=lambda x,n:'%02d:%02d:%05.2f'%(int(x),int(x%1*60),x*3600%60) if n else '%02d:%02d:%04.1f'%(int(x),int(x%1*60),x*3600%60); return q(h,1),s+q(d,0)
DR={**{k:v[0] for k,v in json.load(open('F:/Clusters/nova/sn/dr3_fill.json')).items()},**json.load(open('F:/Clusters/nova/sn/dr3_label.json'))}; R=[]; VD=json.load(open('F:/Clusters/nova/sn/verdict.json')); CL={c['id']:c['cl'] for c in json.load(open('F:/Clusters/nova/sn/cand.json'))}; IR=json.load(open('F:/Clusters/nova/sn/ireb.json')); BO={'yes':'fades together in both colours','unclear':'too noisy to say','too few points':'too few points'}
ids=[i for i,c in C.items() if not c.startswith('KNOWN') and i not in OUT and (i in extra or i in MAN or (i in VD and VD[i]['keep']))]
for i in ids:
    a,d=(T[i]['ra'],T[i]['dec']) if i in T else extra[i]; V=vis.visits(i); T.setdefault(i,{}).update(id=i,ra=a,dec=d,V=[[float(q) for q in v] for v in V]); k=int(V[:,1].argmin()); q=np.hypot((((da[:,0]-a+180)%360)-180)*np.cos(np.radians(d)),da[:,1]-d)*3600; j=int(q.argmin()); g=[r for r in H.get(i,[]) if '| G |' in r]
    host=g[0].split('|')[0].strip() if g else ('2MASX J'+dk[j] if q[j]<120 else ''); off=float(g[0].split('|')[-1])*60 if g else float(q[j])
    r1,r2=hms(a,d); R.append(dict(name=N.get(i,''),gaia_dr4=i,ra_deg='%.5f'%a,dec_deg='%.5f'%d,ra=r1,dec=r2,first_visit=day(V[0,0]),brightest_visit=day(V[k,0]),G_brightest='%.2f'%V[k,1],last_visit=day(V[-1,0]),G_last='%.2f'%V[-1,1],visits=len(V),galaxy=host,arcsec_from_centre='%.1f'%off,redshift=Z.get(i,''),tns_check=C[i] if C[i]!='none' else 'nothing within 30 arcsec',tns_day=DAY.get(i,'2026-12-25'),gaia_automatic_label=CL.get(i,'') or '',gaia_dr3_label_2022=DR.get(i,''),two_colour_test=BO.get((VD.get(i) or {}).get('both',''),''),infrared_glow='yes' if i in IR and min(IR[i]['z1'],IR[i]['z2'])>2.5 else 'no' if i in IR else 'not measured',note=NOTE.get(i,'')))
R.sort(key=lambda r:(r['name']=='',int(r['name'][1:]) if r['name'] else 0,float(r['G_brightest'])))
n=max([int(v[1:]) for v in N.values()]+[0])
for r in R:
    if not r['name']: n+=1; r['name']=N[r['gaia_dr4']]='S%d'%n
json.dump(N,open('F:/Clusters/nova/sn/names.json','w'))
with open(D+'list.csv','w',newline='',encoding='utf8') as f: w=csv.DictWriter(f,R[0]); w.writeheader(); w.writerows(R)
with open(D+'light_curves.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['name','gaia_dr4','date','decimal_year','G','measurements'])
    for r in R: [w.writerow([r['name'],r['gaia_dr4'],day(v[0]),'%.3f'%v[0],'%.2f'%v[1],int(v[2])]) for v in T[r['gaia_dr4']]['V']]
sheet.T.update(T); nc=4; plt.rcParams['font.size']=9
for p in range(0,len(R),16):
    Q=R[p:p+16]; nr=-(-len(Q)//nc); f,ax=plt.subplots(nr,nc*2,figsize=(nc*5.2,nr*2.9)); ax=np.atleast_2d(ax)
    for a in ax.ravel(): a.axis('off')
    for k,r in enumerate(Q):
        x=T[r['gaia_dr4']]; a,b=ax[k//nc,2*(k%nc)],ax[k//nc,2*(k%nc)+1]; im=sheet.Image.open(sheet.D+x['id']+'.jpg').convert('RGB') if os.path.exists(sheet.D+x['id']+'.jpg') else None
        if im: a.imshow(im); m=im.width/2; a.add_patch(plt.Circle((m,m),m*.07,fill=False,color='#ff5030',lw=2))
        else: a.text(.5,.5,'no picture',ha='center')
        a.set_title(r['name']+'  '+r['galaxy'][:22],fontsize=10,loc='left'); V=np.array(x['V']); b.axis('on'); b.plot((V[:,0]-V[0,0])*365.25,V[:,1],'o-',ms=5,lw=1.3,color='#1f5fbf'); b.invert_yaxis(); b.grid(alpha=.3); b.set_title('days from '+r['first_visit'],fontsize=9); b.set_ylabel('G',labelpad=1); [b.spines[s].set_visible(False) for s in('top','right')]
    plt.tight_layout(); plt.savefig(D+f'sheet_{p//16+1}.jpg',dpi=80,pil_kwargs=dict(quality=85)); plt.close()
with open('F:/Clusters/nova/sn/table.md','w',encoding='utf8') as f:
    f.write('| | Position (J2000) | Galaxy | Brightest visit | Last visit | Gaia DR4 number |\n|---|---|---|---|---|---|\n')
    for r in R: f.write(f"| {r['name']} | {r['ra']} {r['dec']} | {r['galaxy']}{', z '+r['redshift'] if r['redshift'] else ''}, {float(r['arcsec_from_centre']):.0f}″ from centre | {r['brightest_visit']}, G {r['G_brightest']} | {r['last_visit']}, G {r['G_last']} | {r['gaia_dr4']} |\n")
print(len(R)); 
