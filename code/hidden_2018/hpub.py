# public files for the hidden supernovae -> repo/hidden_2018/: list.csv, less_certain.csv, light_curves.csv, curves_*.jpg, galaxies_*.jpg ; numbers -> hpub.json
import json,csv,os,math,datetime,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
import verdict,sheet,clean; from PIL import Image
P='F:/Clusters/nova/holes/'; R='C:/Users/HP-Omen/Documents/Sky Hunt/missed-explosions/hidden_2018/'; os.makedirs(R,exist_ok=True)
day=lambda m:(datetime.date(1858,11,17)+datetime.timedelta(int(m))).isoformat() if m else ''
def sx(a,d):
    a=round(a/15*3600,2); g='-' if d<0 else '+'; d=round(abs(d)*3600,1); return f'{int(a//3600):02d}:{int(a%3600//60):02d}:{a%60:05.2f}',f'{g}{int(d//3600):02d}:{int(d%3600//60):02d}:{d%60:04.1f}'
def curve(v): J=json.load(open(P+f"sl/{v['oid']}.json")); return J[v['f']['z']],J
def seen(v):   # brightest moment in the public data: running median of 3 photos within 6 days
    L=np.array(sorted(curve(v)[0]['lc'])); L=L[L[:,0]<58500]; b=None
    for i in range(1,len(L)-1):
        if L[i+1,0]-L[i-1,0]<6:
            m=float(np.median(L[i-1:i+2,1]))
            if b is None or m<b[1]: b=(float(L[i,0]),m,i)
    return b
SM=json.load(open(P+'simbad_sel.json')) if os.path.exists(P+'simbad_sel.json') else {}
def build():
    V=verdict.all(); f=P+'hnames.json'; N=json.load(open(f)) if os.path.exists(f) else {}
    I=[v for v in V if not v['why']]
    for v in sorted((v for v in I if v['oid'] not in N),key=lambda v:v['mh']): N[v['oid']]=f'H{len(N)+1}'
    json.dump(N,open(f,'w')); I.sort(key=lambda v:int(N[v['oid']][1:])); rows=[]; LC=[]
    for v in I:
        w,x,h=v['w'],v['f'],v['h']; H=min((q for q in w['H'] if q['end']),key=lambda q:q['mag'],default=w['H'][0]); b=seen(v); a,d=sx(v['ra'],v['dec']); g=next((s for s in SM.get(v['oid'],[]) if s[2] in('G','GiG','GiC','GiP','rG','LSB','EmG','IG','BiC') ),None)
        rows.append(dict(name=N[v['oid']],ztf_object=v['oid'],ra_deg=f"{v['ra']:.6f}",dec_deg=f"{v['dec']:.6f}",ra=a,dec=d,master_from=day(H['start']),master_to=day(H['end']),missing_light_mag=v['mh'],missing_detections=w['n'],share_negative=round(w['neg'],3),missing_from=day(w['first']),missing_until=day(w['last']),first_public_photo=day(x['t0']),brightest_seen=day(b[0]) if b else '',filter=x['f'][1],explosion_alone_mag=v['sn'],fades_mag='' if x.get('drop') is None else x['drop'],behaviour={'fades':'fades to the light of its galaxy','gone':'fades out of sight'}[x['kind']],mag_per_100_days=x['slope'],fade_strength=x['ss'],photos=x['n'],galaxy=g[1] if g else '',galaxy_r=h['r'] if h and h['R']<=4 else (round(w['gr'],1) if w['gr'] and w['gr']>0 else ''),arcsec_from_centre=h['sep'] if h and h['R']<=4 else round(w['gd'],1),galaxy_redshift=(h['z'] or '') if h and h['R']<=4 else '',redshift_kind=({'spec':'measured','phot':'estimated from colours'}.get(h['q'],'') if h['z'] else '') if h and h['R']<=4 else '',true_brightness=v['A'] if v['A'] is not None else '',other_ztf_objects=' '.join(v['also']),register_check='nothing within 10 arcsec',register_day='2026-12-25'))
        for m,q,e in curve(v)[0]['lc']:
            if m<58900: LC.append((N[v['oid']],x['f'][1],m,q,e))
    with open(R+'list.csv','w',newline='',encoding='utf8') as o: c=csv.DictWriter(o,rows[0]); c.writeheader(); c.writerows(rows)
    with open(R+'light_curves.csv','w',newline='') as o: c=csv.writer(o); c.writerow(('name','filter','mjd','mag','error')); c.writerows(LC)
    U=[v for v in V if v['why']]
    with open(R+'less_certain.csv','w',newline='',encoding='utf8') as o:
        c=csv.writer(o); c.writerow(('ztf_object','ra_deg','dec_deg','missing_light_mag','behaviour','why_not_in_the_list'))
        for v in sorted(U,key=lambda v:v['mh']): c.writerow((v['oid'],v['ra'],v['dec'],v['mh'],v['f']['kind'],v['why']))
    # light curves
    n=48
    for k in range(0,len(I),n):
        f,A=plt.subplots(8,6,figsize=(19,17)); [ax.axis('off') for ax in A.flat[len(I[k:k+n]):]]
        for ax,v in zip(A.flat,I[k:k+n]):
            J=curve(v)[1]; y=[]
            for z,q in J.items():
                s=math.hypot((q['ra']-v['ra'])*math.cos(math.radians(v['dec'])),q['dec']-v['dec'])*3600
                if s>.7 or not q['lc']: continue
                L=np.array(q['lc']); L=L[L[:,0]<59020]; ax.plot((L[:,0]-58119)/365.25+2018,L[:,1],'.',ms=3.5,color={'zg':'#2a9d50','zr':'#d1495b','zi':'#8a6d3b'}[q['f']],alpha=.6); y+=list(L[:,1])
            for q in v['w']['H']:
                if q['start']: ax.axvspan((q['start']-58119)/365.25+2018,(q['end']-58119)/365.25+2018,color='#4a90d9',alpha=.10)
            ax.set_xlim(2018,2020.4); ax.set_xticks([2018,2019,2020]); ax.set_ylim(np.percentile(y,99)+.3,np.percentile(y,1)-.45); ax.tick_params(labelsize=8); ax.set_title(N[v['oid']],fontsize=11,fontweight='bold',loc='left')
            [ax.spines[s].set_visible(False) for s in('top','right')]
        plt.tight_layout(); plt.savefig(P+'t.png',dpi=75); plt.close(); Image.open(P+'t.png').convert('RGB').save(R+f'curves_{k//n+1}.jpg',quality=86)
        sheet.make([(v['oid'],N[v['oid']]) for v in I[k:k+n]],P+'t.png',8); Image.open(P+'t.png').save(R+f'galaxies_{k//n+1}.jpg',quality=88)
    A=[v['A'] for v in I if v['A'] is not None]; q=lambda z:[round(float(t),1) for t in np.percentile(z,[25,50,75])]
    S=dict(n=len(I),less=len(U),abs_n=len(A),abs=q(A),abs_min=min(A),abs_max=max(A),spec=sum(r['redshift_kind']=='measured' for r in rows),gone=sum(v['f']['kind']=='gone' for v in I),sheets=-(-len(I)//n),near=[N[v['oid']] for v in I if v['h'] and v['h']['R']<=4 and v['h']['sep']<.7],mag=q([v['mh'] for v in I]),years=q([(v['w']['last']-v['w']['first'])/365.25 for v in I]),det=sum(v['w']['n'] for v in I)); json.dump(S,open(P+'hpub.json','w'),indent=1); print(S)
    print('no picture',[N[v['oid']] for v in I if not os.path.exists(P+f"pic/{v['oid']}.jpg")]); print('odd brightness',[(N[v['oid']],v['A'],v['h']['z'],v['h']['ze'],v['h']['q'],v['h']['r'],v['h']['sep']) for v in I if v['A'] is not None and (v['A']<-20.5 or v['A']>-15.8)])
if __name__=='__main__': build()
