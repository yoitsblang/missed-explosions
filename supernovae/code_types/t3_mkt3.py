# page of T3: supernovae/register_types.md + .csv, from run3.json, ned3.json, check3.json, check4.json. mkt3.py ["state"]
import json,csv,collections,statistics as st,random,sys,os
B='F:/Clusters/nova/cls/big/'; P='../../supernovae/'; sys.path.insert(0,'F:/Clusters/nova/unrep/rep/now'); import regx,pfx
R={r[2]:r for r in regx.R}; O=json.load(open(B+'run3.json')); H=json.load(open(B+'ned3.json')); S={s[0]:s for s in json.load(open(B+'check3.json'))}; X=json.load(open(B+'check4.json')); el=collections.defaultdict(list); [el[x[0]].append(x) for x in X]
G0={a['id']:a['gal'] for a in json.load(open(B+'at.json',encoding='utf8'))}
PL=json.load(open(B+'plotT3.json')); AM={x[2]:x for x in json.load(open(B+'absm.json'))} if os.path.exists(B+'absm.json') else {}; GC=json.load(open(B+'gsacom.json')) if os.path.exists(B+'gsacom.json') else {}; RO={x['name']:sorted({b[1] for b in x['roch']}-{'unk',''}) for x in json.load(open(B+'roch.json'))} if os.path.exists(B+'roch.json') else {}
import re
def guess(n):
    c=GC.get(n,['','',''])[2]; m=re.search(r'GS-?\s?TEC.*?SN\s*(II-?P|IIp|IIn|Ia|II)?',c,re.I); return ('SN '+(m.group(1) or '')).strip() if m else ''
def dist(z):
    n=400; return sum(1/((1+(i+.5)*z/n)*(.3*(1+(i+.5)*z/n)**3+.7)**.5) for i in range(n))*z/n*13968
T=[]; why=collections.Counter()
for o in O:
    if not o['ok']: continue
    h=H[o['name']]; core=(h['near'] is not None and h['near']<=1.5) or (G0[o['id']] and G0[o['id']][0]<=1.5); z=S[o['name']][3] if o['name'] in S else None; low=o['z']<.004 or (z is not None and z<.004)
    M=AM.get(o['name']); note='core' if core else 'too near' if low else 'galaxy disagrees' if z is not None and abs(z-o['z'])>.02 else 'too bright for a supernova at this distance' if M and M[0]<-20 else 'maybe a flaring star' if o['name']=='2017fzo' else ''; why[note or 'shown']+=1
    c=sorted({f"{x[4]} ({x[2]})" for x in el[o['name']] if 'Candidate' not in x[4]}|({f'{k} (Rochester list)' for k in RO.get(o['name'],[]) if k!='LBV'})|({'interacting transient with hydrogen (Kilpatrick and others 2018; Brennan and others 2022)'} if o['name']=='2016jbu' else set())); rep=R[o['name']][5] if o['name'] in R else o['rep']
    T.append(dict(name=o['name'],gaia_dr4=o['id'],ra=round(float(o['ra']),5),dec=round(float(o['dec']),5),found=str(o['date'])[:10],reported_by=rep.split(',')[0]+(' and others' if ',' in rep else ''),survey_names=o['intern'],type={'Ibc':'Ib/c'}.get(o['type'],o['type']),redshift_from_supernova=o['z'],galaxy_redshift_measured=round(z,5) if z is not None else '',galaxy=h.get('galaxy','') if h['near'] is not None else '',arcsec_from_galaxy=h['near'] if h['near'] is not None else '',million_light_years=int(round(dist(z if z is not None and not note else o['z'])/10)*10),type_named_elsewhere='; '.join(c),colour_estimate_of_galaxy=round(h['red']['Value'],4) if h['near'] is not None and h['red'].get('Value') is not None and not str(h['red'].get('QualityFlag') or '').startswith('S') else '',galaxy_reference=(h['red'].get('RefCode') or '') if h['near'] is not None else '',gaia_team_guess=guess(o['name']),true_brightness=M[1] if M else '',doubt='too faint for type Ia' if M and o['type']=='Ia' and M[0]>-16.5 else 'found wrong by others' if o['name']=='2016N' else '',looks_like=PL[o['name']]['like'],lead=o['lr'],fit=round(o['r'],3),G=round(o['G'],2),not_used_because=note))
T.sort(key=lambda t:(t['not_used_because']!='',t['name'])); print(len(T),dict(why)); U=[t for t in T if not t['not_used_because']]; print(collections.Counter(t['type'] for t in U),'with a type elsewhere',sum(bool(t['type_named_elsewhere']) for t in U),'galaxy unmeasured',sum(t['galaxy_redshift_measured']=='' for t in U))
json.dump(T,open(B+'t3table.json','w'),indent=0)
if '--write' in sys.argv:
    with open(P+'register_types.csv','w',newline='',encoding='utf8') as f: w=csv.DictWriter(f,list(T[0]),lineterminator='\n'); w.writeheader(); w.writerows(T)
