# build the never_registered list: list.csv possible.csv left_out.csv light_curves.csv + counts      npub.py -> out/
import json,csv,math,collections,datetime,os,sys; sys.path.insert(0,'F:/Clusters/nova/unrep')
P='F:/Clusters/nova/unrep/'; Q=P+'out/'; J=json.load(open(P+'judged.json')); K=json.load(open(P+'klass.json')); D=json.load(open(P+'dr.json')); DU=json.load(open(P+'dust.json')); S=json.load(open(P+'final_simbad.json')); SH=json.load(open(P+'shape.json')); LF={x['oid']:x for x in json.load(open(P+'left.json'))}
from judge import MU
day=lambda m:(datetime.date(1858,11,17)+datetime.timedelta(int(m))).isoformat()
def sx(a,d):
    h=a/15; H=int(h); M=int((h-H)*60); s=((h-H)*60-M)*60; g='-' if d<0 else '+'; d=abs(d); A=int(d); B=int((d-A)*60); C=((d-A)*60-B)*60
    if round(s,2)>=60: s=0; M+=1
    if round(C,1)>=60: C=0; B+=1
    return f'{H:02d}:{M:02d}:{s:05.2f}',f'{g}{A:02d}:{B:02d}:{C:04.1f}'
def sep(a,d,x,y): return math.degrees(math.acos(min(1,math.sin(math.radians(d))*math.sin(math.radians(y))+math.cos(math.radians(d))*math.cos(math.radians(y))*math.cos(math.radians(a-x)))))
GAL={'G','rG','LSB','GiG','GiC','GiP','BiC','PaG','IG','EmG','H2G','SBG','LIN','GrG','ClG','IR','UV','X','Rad','NIR','bCG'}
VV={x[2]:x for x in json.load(open(P+'lancel.json'))}   # van Velzen & Stein 2024: flares in galaxy centres, with a class for some
def vv(o,a,d):
    x=VV.get(o) or next((x for x in VV.values() if abs(x[1]-d)<.0006 and abs(x[0]-a)*math.cos(math.radians(d))<.0006),None)
    return 'no' if x is None else 'yes' if x[3]=='Unknown' else 'yes, as '+x[3]
AN=json.load(open(P+'anil.json')); AL=[(float(r['RA']),float(r['DEC']),o) for o,r in AN.items()]   # Anilkumar, van Velzen and others 2026: 12,251 flares near galaxy centres, with computed chances
def an(o,a,d):
    r=AN.get(o) or next((AN[n] for x,y,n in AL if abs(y-d)<.0006 and abs(x-a)*math.cos(math.radians(d))<.0006),None)
    if r is None: return 'no'
    c=[(float(r[k+'_prob_PRF']),n) for k,n in(('SN','supernova'),('TDE','torn star'),('AGN','active core')) if r.get(k+'_prob_PRF')]; return 'yes'+(f': {max(c)[1]} {max(c)[0]:.2f}' if c else '')
HL=json.load(open(P+'notes.json')) if os.path.exists(P+'notes.json') else {}
def build():
    A,B=[],[]
    for o,v in J.items():
        if v['why']: continue
        k=K[o]; b=k['best']; n=[]; g=b['rise']>=.5 and b['fall']>=.5 and k['nights']>=8 and not k['point']
        if sep(v['ra'],v['dec'],10.68,41.27)<2: g=False; n.append('in the direction of the Andromeda galaxy (M31): could be a nova there')
        if k['point']: n.append('the galaxy looks like a point in Pan-STARRS')
        r=D.get(o); out=''
        if r is not None:
            c=0
            for q in r:
                t=[x[0] for x in q['up']]; c=max([c]+[sum(1 for y in t if 0<=y-x<=30) for x in t])
            tot=sum(q['n'] for q in r); out='quiet' if c<3 and tot>=20 else 'some brighter nights' if c>=3 else 'too few measurements'
            if c>=3: g=False
        w=[f'{x[1]} ({x[2]}) {x[0]}"' for x in S.get(o,[]) if x[2] not in GAL]
        if w: n.append('SIMBAD: '+'; '.join(w[:2]))
        if v['gaia']: n.append(f"seen by Gaia DR4 {v['gaia'][0][0]} (G {v['gaia'][0][2]}, {v['gaia'][0][4]} passes)")
        if o in HL: n.append(HL[o])
        f='r' if 'r' in SH[o]['b'] and SH[o]['b']['r'].get('n',0)>=3 else 'g'; pk=SH[o]['b'].get(f,{}).get('pk') or v['pk']; tp=SH[o]['b'].get(f,{}).get('tp') or b['tpk']; ar=DU.get(o); ax=None if ar is None else ar*(2.27 if f=='r' else 3.17)
        z=v.get('z'); M='' if not z or ax is None else round(pk-ax-MU(z),1); h=v['host']; ra,de=sx(v['ra'],v['dec'])
        if M!='' and (M<-22 or M>-14.5): M=''; n.append('the distance does not fit the brightness')
        R=dict(ztf_object=o,ra_deg=f"{v['ra']:.6f}",dec_deg=f"{v['dec']:.6f}",ra=ra,dec=de,first_alert=day(LF[o]['firstmjd']),last_alert=day(LF[o]['lastmjd']),brightest_seen=day(tp),filter=f,brightest_mag=round(pk,2),nights_with_alerts=k['nights'],galactic_latitude=v['b'],dust_magnitudes='' if ax is None else round(ax,2),galaxy={'galaxy':'yes','none':'none seen','nodata':'no deep picture'}[k['host']],arcsec_from_galaxy_core=h['s'] if h else '',galaxy_r_mag=round(h['r'],2) if h else '',redshift=round(z,3) if z else '',redshift_kind=v.get('zk','') if z else '',true_brightness=M,quiet_outside_the_flare=out,also_in_Garretson_2021='yes' if v['garr'] else 'no',also_in_van_Velzen_2024=vv(o,v['ra'],v['dec']),also_in_Anilkumar_2026=an(o,v['ra'],v['dec']),note=' | '.join(n)); (A if g else B).append(R)
    key=lambda r:r['first_alert']; A.sort(key=key,reverse=True); B.sort(key=key,reverse=True); return A,B
if __name__=='__main__':
    A,B=build()
    for f,L in(('list.csv',A),('possible.csv',B)):
        w=csv.DictWriter(open(Q+f,'w',newline='',encoding='utf8'),L[0].keys()); w.writeheader(); w.writerows(L)
    w=csv.writer(open(Q+'light_curves.csv','w',newline='')); w.writerow(('ztf_object','mjd','filter','mag','error'))
    for r in A+B:
        for x in sorted(json.load(open(P+'d/'+r['ztf_object']+'.json'))['det'],key=lambda x:x['mjd']):
            if x['isdiffpos'] in(1,'1','t'): w.writerow((r['ztf_object'],round(x['mjd'],4),'gri'[x['fid']-1],round(x['magpsf'],3),round(x['sigmapsf'],3)))
    for n,L in(('A',A),('B',B)):
        M=sorted(r['true_brightness'] for r in L if r['true_brightness']!=''); print(n,len(L),'not in Garretson',sum(r['also_in_Garretson_2021']=='no' for r in L),'van Velzen',collections.Counter(r['also_in_van_Velzen_2024'] for r in L),'in neither',sum(r['also_in_Garretson_2021']=='no' and r['also_in_van_Velzen_2024']=='no' and r['also_in_Anilkumar_2026']=='no' for r in L),'Anilkumar',collections.Counter(r['also_in_Anilkumar_2026'].split(' 0')[0].split(' 1')[0] for r in L),'galaxy',collections.Counter(r['galaxy'] for r in L),'years',sorted(collections.Counter(r['first_alert'][:4] for r in L).items()),'M',len(M),[M[int(len(M)*q)] for q in(.16,.5,.84)],'quiet',collections.Counter(r['quiet_outside_the_flare'] for r in L),'measured z',sum(r['redshift_kind']=='measured' for r in L),'offset med',sorted(r['arcsec_from_galaxy_core'] for r in L if r['arcsec_from_galaxy_core']!='')[::max(1,sum(r['arcsec_from_galaxy_core']!='' for r in L)//4)])
    print('A brightest',sorted((r['brightest_mag'],r['ztf_object'],r['also_in_Garretson_2021'],r['quiet_outside_the_flare']) for r in A)[:25])
