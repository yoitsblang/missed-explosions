# hidden_2018, second round: list.csv, less_certain.csv, light_curves.csv, photos_*.jpg (light curve, galaxy, photo of 2018, later photo, difference) ; numbers -> hpub2.json     H1-H95 keep their names
import json,csv,os,math,datetime,collections,numpy as np,matplotlib,sys; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from PIL import Image
import verdict,hsum,absm,known,other
P='F:/Clusters/nova/holes/'; R='../../hidden_2018/'; PIC='pics' in sys.argv
day=lambda m:(datetime.date(1858,11,17)+datetime.timedelta(int(m))).isoformat() if m else ''
def sx(a,d):
    a=round(a/15*3600,2); g='-' if d<0 else '+'; d=round(abs(d)*3600,1); return f'{int(a//3600):02d}:{int(a%3600//60):02d}:{a%60:05.2f}',f'{g}{int(d//3600):02d}:{int(d%3600//60):02d}:{d%60:04.1f}'
def curves(v):
    f=P+f"sl/{v['oid']}.json"; D=json.load(open(f)) if os.path.exists(f) else {}; O=[]
    for z,q in D.items():
        s=math.hypot((q['ra']-v['ra'])*math.cos(math.radians(v['dec'])),q['dec']-v['dec'])*3600
        if (s<1.0 or z==v['f'].get('z')) and q['lc']: O.append((z,q['f'],sorted(q['lc'])))
    return O
def seen(v):
    C=curves(v); c=[x for x in C if x[0]==v['f'].get('z')] or sorted(C,key=lambda x:-len(x[2]))[:1]; b=None
    if not c: return None
    L=np.array(c[0][2]); L=L[L[:,0]<58500]
    for i in range(1,len(L)-1):
        if L[i+1,0]-L[i-1,0]<6:
            m=float(np.median(L[i-1:i+2,1])); 
            if b is None or m<b[1]: b=(float(L[i,0]),m)
    return b
GS=json.load(open(P+'gsum.json')); R2=json.load(open(P+'r2.json')); XS=json.load(open(P+'cross2.json'))
V=verdict.all(); f=P+'hnames.json'; N=json.load(open(f)); I=[v for v in V if not v['why']]
for v in sorted((v for v in I if v['oid'] not in N),key=lambda v:v['mh']): N[v['oid']]=f'H{len(N)+1}'
json.dump(N,open(f,'w')); I.sort(key=lambda v:int(N[v['oid']][1:])); rows=[]; LC=[]; OLD={r['ztf_object']:r for r in csv.DictReader(open(P+'list_r1.csv',encoding='utf8'))}
for v in I:
    o=v['oid']; w,x,h=v['w'],v['f'],v['h']; H=min((q for q in w['H'] if q['end']),key=lambda q:q['mag'],default=w['H'][0]); b=seen(v); a,d=sx(v['ra'],v['dec']); hd=hsum.get(o); g=GS.get(o); g=g if g and g['k'] in('short life','flare') and g['win'] and g['sep']<.25 else None; vs=[q for q in XS.get(o,[]) if q[0]=='aavsovsx']; old=OLD.get(o,{}); on=h and h['R']<=4
    A=v['A'] if v['A'] is not None and -21.6<=v['A']<=-14.5 else ''
    how={'fades':'fades to the light of its galaxy','gone':'fades out of sight','depth':'was brighter in 2018 by the light that is missing','gaia':'short-lived source in Gaia DR4'}[x['kind']]
    rows.append(dict(name=N[o],round=1 if o in OLD else 2,ztf_object=o,ra_deg=f"{v['ra']:.6f}",dec_deg=f"{v['dec']:.6f}",ra=a,dec=d,master_from=day(H['start']),master_to=day(H['end']),missing_light_mag=v['mh'],missing_detections=w['n'],share_negative=round(w['neg'],3),missing_from=day(w['first']),missing_until=day(w['last']),brightest_seen=day(b[0]) if b else day(g['tp']) if g else '',filter=(x['f'][1] if x['kind']!='gaia' else 'Gaia G'),explosion_alone_mag=v['sn'] if x['kind']!='gaia' else '',fades_mag='' if x.get('drop') is None else x['drop'],behaviour=how,photo_test={'dot':'sharp dot','weak':'weak dot','odd':'not clean'}.get(hsum.state(hd),''),dot_signal_to_noise=hd['sn'] if hd and hd.get('sn') else '',photos_with='' if not hd else ' '.join(sorted(set(hd.get('de',[])))),photos_after='' if not hd else ' '.join(sorted(set(hd.get('dl',[])))),gaia_dr4_source=g['sid'] if g else '',gaia_brightest=f"{g['mp']} on {day(g['tp'])}" if g else '',galaxy=old.get('galaxy',''),galaxy_r=h['r'] if on else (round(w['gr'],1) if w['gr'] and w['gr']>0 else ''),arcsec_from_centre=h['sep'] if on else round(w['gd'],1),galaxy_redshift=(h['z'] or '') if on else '',redshift_kind=({'spec':'measured','phot':'estimated from colours'}.get(h['q'],'') if h['z'] else '') if on else '',true_brightness=A,filed_as_variable_star=vs[0][2] if vs else '',other_ztf_objects=' '.join(v['also']),register_check='nothing within 10 arcsec' if not v['sib'] else 'older or later event near: '+v['sib'][0],register_day='2026-12-26'))
    for z,q,L in curves(v):
        for m,mg,e in L:
            if m<58900: LC.append((N[o],q[1],m,mg,e))
json.dump(rows,open(P+'rows2.json','w'))
with open(R+'list.csv','w',newline='',encoding='utf8') as o: c=csv.DictWriter(o,rows[0]); c.writeheader(); c.writerows(rows)
with open(R+'light_curves.csv','w',newline='') as o: c=csv.writer(o); c.writerow(('name','filter','mjd','mag','error')); c.writerows(LC)
U=[v for v in V if v['why']]
with open(R+'less_certain.csv','w',newline='',encoding='utf8') as o:
    c=csv.writer(o); c.writerow(('ztf_object','ra_deg','dec_deg','missing_light_mag','behaviour','photo_test','why_not_in_the_list'))
    for v in sorted(U,key=lambda v:v['mh']): c.writerow((v['oid'],v['ra'],v['dec'],v['mh'],v['f']['kind'],hsum.state(hsum.get(v['oid'])),v['why']))
# known events that pass the same tests
L=json.load(open(P+'lst.json')); X=[(u['oid'],u['ra'],u['dec']) for u in L]; K=known.best(X,10); O=other.near(X,10); ty=collections.Counter(); st=collections.Counter()
for u in L:
    t=[str(x[3]) for x in (K.get(u['oid']) or [])+(O.get(u['oid']) or []) if len(x)>3 and x[3] and x[3]!='Candidate' and not str(x[3])[:2]=='20']; ty[t[0] if t else 'none']+=1; st[hsum.state(hsum.get(u['oid']))]+=1
M=sorted(r['true_brightness'] for r in rows if r['true_brightness']!=''); q=lambda f:M[int(len(M)*f)]
S=dict(n=len(rows),new=sum(r['round']==2 for r in rows),less=len(U),abs_n=len(M),abs=[q(.25),q(.5),q(.75)],spec=sum(r['redshift_kind']=='measured' for r in rows),near=[r['name'] for r in rows if float(r['arcsec_from_centre'])<.7],dot=collections.Counter(r['photo_test'] for r in rows),dot1=collections.Counter(r['photo_test'] for r in rows if r['round']==1),notdot=[r['name'] for r in rows if r['photo_test']!='sharp dot'],gaia=[r['name'] for r in rows if r['gaia_dr4_source']],vsx=[r['name'] for r in rows if r['filed_as_variable_star']],sib=[(r['name'],r['register_check']) for r in rows if 'near' in r['register_check']],known=len(L),types=dict(ty),known_dot=dict(st),beh=collections.Counter(r['behaviour'] for r in rows),det=sum(r['missing_detections'] for r in rows))
json.dump(S,open(P+'hpub2.json','w')); print(json.dumps(S)[:3500])
if PIC:
    W={r['name']:r for r in rows}; n=36; C=4
    for p in range(0,len(I),n):
        B=I[p:p+n]; rr=-(-len(B)//C); F,A=plt.subplots(rr,5*C,figsize=(26,1.8*rr+.2),gridspec_kw=dict(width_ratios=[2.5,1,1,1,1]*C),squeeze=False); [a.axis('off') for a in A.flat]
        for j,v in enumerate(B):
            o=v['oid']; a=A[j//C,5*(j%C):5*(j%C)+5]; a[0].axis('on'); y=[]
            for z,b,L in curves(v):
                L=np.array(L); L=L[L[:,0]<59400]
                if len(L)<3: continue
                a[0].plot((L[:,0]-58119)/365.25+2018,L[:,1],'.',ms=2.5,color={'zg':'#2a9d50','zr':'#d1495b','zi':'#8a6d3b'}[b],alpha=.7); y+=list(L[:,1])
            for q in v['w']['H']:
                if q['start']: a[0].axvspan((q['start']-58119)/365.25+2018,(q['end']-58119)/365.25+2018,color='#4a90d9',alpha=.10)
            if y: a[0].set_ylim(np.percentile(y,99.5)+.2,np.percentile(y,.5)-.35)
            else: a[0].set_yticks([]); a[0].text(.5,.5,'no public light curve;\nseen by Gaia',ha='center',va='center',fontsize=8,transform=a[0].transAxes)
            a[0].set_xlim(2018.1,2021.4); a[0].set_xticks([2019,2020,2021]); a[0].tick_params(labelsize=6,length=2); a[0].set_title(N[o]+f"  {W[N[o]]['brightest_seen']}",fontsize=9,fontweight='bold',loc='left'); [a[0].spines[s].set_visible(False) for s in('top','right')]
            g=P+f'pic/{o}.jpg'
            if os.path.exists(g): im=Image.open(g); k=im.size[0]; a[1].imshow(im); c=k/2; a[1].plot([c-.13*k,c-.05*k],[c,c],'w-',lw=1); a[1].plot([c,c],[c-.13*k,c-.05*k],'w-',lw=1)
            f=P+f'hd/df/{o}.npz'
            if os.path.exists(f):
                z=np.load(f)
                for b,k,t in zip(a[2:],'abd',('2018','later','difference')):
                    if k not in z.files: continue
                    m=z[k]; q=np.nanmedian(m); s=1.48*np.nanmedian(abs(m-q)); b.imshow(m,origin='lower',cmap='gray',vmin=q-3*s,vmax=q+(12 if k=='d' else 25)*s)
                    if j<C: b.set_title(t,fontsize=8)
        plt.tight_layout(pad=.3); plt.savefig(R+f'photos_{p//n+1}.jpg',dpi=80,pil_kwargs=dict(quality=80)); plt.close(); print(p//n+1,os.path.getsize(R+f'photos_{p//n+1}.jpg')//1000,'kB',flush=True)
