# families: list of galaxies with >=2 explosions, at least one of them not registered -> fam.json + big picture of each (hips2fits / legacy)
import json,pickle,csv,math,sys,numpy as np
sys.path.insert(0,'../../holes'); import known
R='../../'; T={t[2]:t for t in pickle.load(open('tns.pkl','rb'))}; OSC={t[3]:t for t in known.table() if t[2]=='OSC'}
E={}
for f in('supernovae/list','supernovae/small_galaxies','hidden_2018/list','filed_as_stars/list','never_registered/list','never_registered/possible'):
    for r in csv.DictReader(open(R+f+'.csv',encoding='utf8')): E[r.get('name') or r['ztf_object']]=dict(page=f.split('/')[0],n=r.get('name') or r['ztf_object'],o=r.get('ztf_object',''),ra=float(r['ra_deg']),dec=float(r['dec_deg']),date=(r.get('brightest_visit') or r.get('brightest_seen') or r.get('brightest_about') or '')[:10],mag=r.get('G_brightest') or r.get('explosion_alone_mag') or r.get('brightest_mag'),gal=r.get('galaxy',''),gc=r.get('arcsec_from_centre') or r.get('arcsec_from_galaxy_core'),z=r.get('redshift') or r.get('galaxy_redshift'),zk=r.get('redshift_kind',''))
new=lambda n,ra,de,d,m:dict(page='siblings',n=n,o=n,ra=ra,dec=de,date=d,mag=m,gal='',gc='',z='',zk='')
FAM='''S79:SN 2021cah,SN 2022dbk,SN 2026amsi
S43:SN 2026bsa
S1:osc SN2008fj
S32:osc SN2014O
S115:osc SN2014cu
S13:SN 2026abyk
S84:SN 2023rai
S119:SN 2026omv
S127:SN 2023bg
S136:SN 2024gke
S10:AT 2026imo
S21:AT 2022py
S55:AT 2017ym
S74:AT 2024eyt
S78:AT 2026azk
S95:AT 2022cwg
S100:AT 2025smc
S109:AT 2021adse
S129:AT 2026an
S152:AT 2026amfm
S177:AT 2023lkp
S104:SN 2020axk,AT 2024dtt
H48:AT 2024au
H115:AT 2025scb
H159:AT 2022aasl
H190:AT 2026vtk
ZTF20abjwvak:AT 2016ihv
ZTF21abbukgg:AT 2024hye
ZTF18abskuxt:SN 2025sbw
ZTF18aatbzry:osc PTF10jdw
ZTF18acekajp:osc PS15bob'''
byo={e['o']:k for k,e in E.items() if e['o']}; F=[]
for l in FAM.split('\n'):
    a,b=l.split(':'); a=a if a in E else byo[a]; e=E[a]; P=[]
    for p in b.split(','):
        t=OSC.get(p[4:]) if p.startswith('osc') else T[p]; P.append(dict(n=p.replace('osc ',''),type=(t[4] if p.startswith('osc') else t[3]),z=('' if p.startswith('osc') else t[4]),date=t[5],mag=t[6],ra=t[1],dec=t[0],grp='' if p.startswith('osc') else t[8],alias='' if p.startswith('osc') else t[9]))
    for p in P: p['sep']=round(math.hypot((p['ra']-e['ra'])*math.cos(math.radians(e['dec'])),p['dec']-e['dec'])*3600,1)
    F.append(dict(e=e,P=P))
json.dump(F,open('fam.json','w'),indent=0)
for f in F: e=f['e']; print(e['n'],e['o'],e['date'],e['mag'],e['gal'],e['gc'],e['z'],e['zk'],'|',[(p['n'],p['type'],p['z'],p['date'],p['mag'],p['sep']) for p in f['P']])
