# public files for the supernovae filed as stars -> repo/filed_as_stars/ : list.csv, light_curves.csv, not_in_the_list.csv, evidence_N.jpg, examples.jpg ; numbers -> sr/fpub.json
import json,csv,os,math,datetime,sys,numpy as np,matplotlib; sys.path.append('F:/Clusters/nova/holes'); sys.path.append('F:/Clusters/nova/holes/sr'); matplotlib.use('Agg'); import matplotlib.pyplot as plt; import fsel; from PIL import Image
P='F:/Clusters/nova/holes/'; D='repo/missed-explosions/filed_as_stars/'; os.makedirs(D,exist_ok=True)
day=lambda m:(datetime.date(1858,11,17)+datetime.timedelta(int(m))).isoformat()
def sx(a,d):
    a=round(a/15*3600,2); g='-' if d<0 else '+'; d=round(abs(d)*3600,1); return f'{int(a//3600):02d}:{int(a%3600//60):02d}:{a%60:05.2f}',f'{g}{int(d//3600):02d}:{int(d%3600//60):02d}:{d%60:04.1f}'
COL={'zg':'#2a9d50','zr':'#d1495b','zi':'#8a6d3b'}
def lc(i): return json.load(open(P+f'sr/sl/{i}.json'))
def curve(ax,v,x1=2021.5,ms=2.5):
    y=[]
    for z,q in lc(v['id']).items():
        L=np.array(q['lc']).reshape(-1,3)
        if len(L)<4: continue
        t=(L[:,0]-58119)/365.25+2018; ax.plot(t,L[:,1],'.',ms=ms,alpha=.55,color=COL[q['f']]); y+=list(L[t<x1,1])
    ax.set_xlim(2018,x1); ax.set_ylim(np.percentile(y,99.3)+.15,np.percentile(y,.4)-.35); [ax.spines[s].set_visible(False) for s in('top','right')]
def dots(ax,A,s=None,m=None):
    A=np.asarray(A); s=s or 1.48*np.median(abs(A-np.median(A))); ax.imshow(A[8:33,8:33],origin='lower',cmap='gray_r',vmin=-3*s,vmax=m or max(8*s,.7*A[15:26,15:26].max())); ax.axis('off')
best=lambda v:min(fsel.pmag(v['x']),v['r']['mp'])   # light of the explosion alone at its brightest: from the photos or from the light curve
HL=[(r['name'],float(r['ra_deg']),float(r['dec_deg'])) for r in csv.DictReader(open(D+'../hidden_2018/list.csv',encoding='utf8'))]+[(r['name'],float(r['ra_deg']),float(r['dec_deg'])) for r in csv.DictReader(open(D+'../supernovae/list.csv',encoding='utf8'))]
def HN(v): c=math.cos(math.radians(v['dec'])); return ' '.join(n for n,x,y in HL if abs(y-v['dec'])<.002 and math.hypot((x-v['ra'])*c,y-v['dec'])*3600<2.5)
AL=json.load(open(P+'sr/alerce.json')); SG=json.load(open(P+'sr/sign.json')); sg=lambda v,k:sum(SG[q[0]][k] for q in AL.get(v['id'],[]) if q[4]<1.3 and q[0] in SG)   # ZTF alerts: 0 new light during the flare, 1 missing light during, 2 new light at any other time, 3 missing light at any other time
def build():
    V=fsel.all(); f=P+'sr/fnames.json'; N=json.load(open(f)) if os.path.exists(f) else {}; I=[v for v in V if not v['why']]
    for v in sorted((v for v in I if v['id'] not in N),key=best): N[v['id']]=f'F{len(N)+1}'
    json.dump(N,open(f,'w')); I.sort(key=lambda v:int(N[v['id']][1:])); rows=[]; LC=[]
    for v in I:
        r,x,h=v['r'],v['x'],v['h']; a,d=v['ra'],v['dec']
        if x.get('e') is not None and abs(x['e'])<4 and abs(x['n'])<4: d2=d+x['n']/3600; a2=a+x['e']/3600/math.cos(math.radians(d))
        else: a2,d2=a,d
        A,B=sx(a2,d2); g=h if h and h['R']<=4 else None
        rows.append(dict(name=N[v['id']],filed_as=v['id'].replace('ZTFJ','ZTF J'),filed_type=v['o']['type'],period_given_there=round(v['o']['per'],2),in_VSX='yes' if v['vsx'] else 'no',ra_deg=f'{a2:.6f}',dec_deg=f'{d2:.6f}',ra=A,dec=B,brightest_about=day(r['tp']),filter=r['f'][1],explosion_alone_mag=best(v),days_above_40_percent=r['dur'],flare_signal_to_noise=r['sn'],dot_signal_to_noise=x['sn'],arcsec_from_galaxy_core=x.get('core'),arcsec_error=x.get('err'),photos_at_flare=' '.join(sorted(set(x['de']))),photos_later=' '.join(sorted(set(x['dl']))),galaxy_r_mag=g and g['r'],redshift=g and g['z'],redshift_kind=g and {'spec':'measured','phot':'estimated from colours'}.get(g['q'],''),redshift_error=g and g['ze'] or '',true_brightness=v['A'],also_published_as=HN(v),note='estimated distance does not fit (it would give '+str(v['odd'])+')' if v['odd'] is not None else '',ztf_object=' '.join(q[0] for q in AL.get(v['id'],[]) if q[4]<1.3),alerts_of_new_light_at_the_flare=sg(v,0),alerts_of_missing_light_later=sg(v,3)))
        for z,q in lc(v['id']).items():
            for m,y,e in q['lc']: LC.append((N[v['id']],q['f'][1],q['field'],m,y,e)) if m<59300 else None
    with open(D+'list.csv','w',newline='',encoding='utf8') as o: c=csv.DictWriter(o,rows[0]); c.writeheader(); c.writerows(rows)
    with open(D+'light_curves.csv','w',newline='') as o: c=csv.writer(o); c.writerow(('name','filter','field','mjd','mag','error')); c.writerows(LC)
    U=[v for v in V if v['why'] and not v['why'].startswith('WAIT')]
    with open(D+'not_in_the_list.csv','w',newline='',encoding='utf8') as o:
        c=csv.writer(o); c.writerow(('filed_as','ra_deg','dec_deg','why')); [c.writerow((v['id'].replace('ZTFJ','ZTF J'),v['ra'],v['dec'],v['why'])) for v in U]
    for z in os.listdir(D):
        if z.startswith('evidence_'): os.remove(D+z)
    n=42; R=14
    for k in range(0,len(I),n):
        S=I[k:k+n]; F,A=plt.subplots(R,9,figsize=(20,25),gridspec_kw=dict(width_ratios=[1,1,2.4]*3)); [a.axis('off') for a in A.flat]
        for j,v in enumerate(S):
            a,b,c=A[j//3,3*(j%3):3*(j%3)+3]; q=P+f"pic/{v['id']}.jpg"
            if os.path.exists(q): a.imshow(Image.open(q).crop((30,30,130,130)))
            a.set_title(N[v['id']],fontsize=11,fontweight='bold',loc='left'); dots(b,np.load(P+f"df/{v['id']}.npz")['d']); c.axis('on'); curve(c,v); c.tick_params(labelsize=7); c.set_xticks([2018,2019,2020,2021])
        plt.tight_layout(); plt.savefig(P+'t.png',dpi=70); plt.close(); Image.open(P+'t.png').convert('RGB').save(D+f'evidence_{k//n+1}.jpg',quality=85)
    # six examples: at the flare, later, difference, colour, curve
    X=sorted((v for v in I if v['x']['sn']>=20 and v['x']['ne']>=4 and v['r']['nfar']>150),key=lambda v:-(v['x'].get('core') or 0)*min(v['x']['sn'],60)); X=[v for v in X if (v['x'].get('core') or 0)<6][:6]; F,A=plt.subplots(len(X),5,figsize=(15,2.55*len(X)),gridspec_kw=dict(width_ratios=[1,1,1,1,2.6]),squeeze=False)
    for w,v in zip(A,X):
        z=np.load(P+f"df/{v['id']}.npz"); s=1.48*np.median(abs(z['b']-np.median(z['b']))); m=.8*z['a'][15:26,15:26].max(); dots(w[0],z['a'],s,m); dots(w[1],z['b'],s,m); dots(w[2],z['d']); q=P+f"pic/{v['id']}.jpg"; w[3].axis('off')
        if os.path.exists(q): w[3].imshow(Image.open(q).crop((30,30,130,130)))
        w[0].set_title(N[v['id']],fontsize=13,fontweight='bold',loc='left'); curve(w[4],v,2025.5,3); w[4].tick_params(labelsize=9)
        if v is X[0]: w[1].set_title('later',fontsize=11); w[2].set_title('difference',fontsize=11); w[3].set_title('galaxy in colour',fontsize=11); w[4].set_title('brightness in green, red and infrared light',fontsize=11)
        else: pass
    A[0][0].set_title(N[X[0]['id']]+'   2018' ,fontsize=13,fontweight='bold',loc='left'); plt.tight_layout(); plt.savefig(P+'t.png',dpi=78); plt.close(); Image.open(P+'t.png').convert('RGB').save(D+'examples.jpg',quality=88)
    B=[v['A'] for v in I if v['A'] is not None]; c=[v['x']['core'] for v in I if v['x'].get('core') is not None]; q=lambda z,p=(25,50,75):[round(float(t),2) for t in np.percentile(z,p)]
    S=dict(n=len(I),wait=sum((v['why'] or '').startswith('WAIT') for v in V),out=len(U),vsx=sum(bool(v['vsx']) for v in I),abs=q(B),abs_n=len(B),spec=sum(r['redshift_kind']=='measured' for r in rows),core=q(c),core_far=sum(z>=.4 for z in c),core_near=[N[v['id']] for v in I if (v['x'].get('core') if v['x'].get('core') is not None else 9)<max(.25,2*(v['x'].get('err') or 0))],dates=[min(r['brightest_about'] for r in rows),max(r['brightest_about'] for r in rows)],before_may=sum(r['brightest_about']<'2018-05-04' for r in rows),before_july=sum(r['brightest_about']<'2018-07-01' for r in rows),sheets=-(-len(I)//n),ex=[N[v['id']] for v in X],mag=q([best(v) for v in I],(0,50,100)),alsoH=[[N[v['id']],HN(v)] for v in I if HN(v)],odd=[N[v['id']] for v in I if v['odd'] is not None],alerts=sum(sg(v,0)>0 for v in I),alerts_max=max(sg(v,0) for v in I),again=sum(sg(v,2)>0 for v in I),holes=[N[v['id']] for v in I if sg(v,3)>0],types=[sum(v['o']['T']==k for v in I) for k in(2,6)],first=[dict(name=N[v['id']],id=v['id'],A=v['A'],z=v['h'] and v['h']['z'],tp=day(v['r']['tp'])) for v in I[:1]]); json.dump(S,open(P+'sr/fpub.json','w')); print(S)
if __name__=='__main__': build()
