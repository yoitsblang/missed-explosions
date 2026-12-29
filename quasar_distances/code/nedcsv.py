import json,csv,sys,collections
sys.argv=['x','0']
from nedapi import R,D
Z=json.load(open('nedzall.json'))
f=lambda s: float(s) if s not in('',None) else None
out=[];c=collections.Counter()
for r in R:
    zn=float(r['z_new']); L=Z.get(r['name'])
    if not L: c['no z in NED',r['certainty']]+=1; continue
    fid=[x for x in L if x['Fiducial'] in('1','T','true')] or L[:1]
    zf=f(fid[0]['Redshift (z)']); oth=[x for x in L if x is not fid[0]]
    d=abs(zf-zn)/(1+zn)
    good=[x for x in oth if f(x['Redshift (z)']) is not None and abs(f(x['Redshift (z)'])-zn)/(1+zn)<0.02]
    if d<=0.03: c['NED right',r['certainty']]+=1; continue
    if r['name'] in('Q 0100-327','DESJ230329.90-484430.5'): c['two objects, left out',r['certainty']]+=1; print('left out',r['name']); continue
    s,e=f(r['z_SDSS_DR20']),f(r['z_DESI_DR1'])
    conf=[]
    bad=[]
    for n,v in(('SDSS DR20',s),('DESI DR1',e)):
        if v is not None: (conf if abs(v-zn)/(1+zn)<0.02 else bad).append(f'{n} {v}')
    c['NED wrong',r['certainty'],'spectrum agrees' if conf else ('spectrum disagrees' if bad else 'no spectrum')]+=1
    if good: c['right value already in NED but not preferred',r['certainty']]+=1
    o=min((w for w in D[r['name']] if w['Redshift (z)']),key=lambda w:float(w['Separation']))
    out.append(dict(ned_name=o['Object Name'],other_name=r['name'],ra=r['ra'],dec=r['dec'],z_in_ned=zf,ned_reference=fid[0]['Reference'],
      z_suggested=zn,confirmed_by_public_spectrum='; '.join(conf),other_spectrum_disagrees='; '.join(bad),right_z_already_in_ned='; '.join(f"{x['Redshift (z)']} {x['Reference']}" for x in good),
      confidence=r['certainty'],h_line_sigma_at_suggested_z=r['hydrogen_sigma_at_new_place'],h_line_sigma_at_ned_z=r['hydrogen_sigma_at_old_place'],origin_of_old_value=r['published_by']))
for k,v in sorted(c.items(),key=str): print(k,v)
P=[o for o in out if o['confidence']=='proven']
P.sort(key=lambda o:(not o['confirmed_by_public_spectrum'],float(o['ra'])))
print(len(P)); print(collections.Counter(o['ned_reference'] for o in P).most_common(14))
for o in P:
    if o['right_z_already_in_ned'] or o['other_spectrum_disagrees']: print(o['ned_name'],o['z_in_ned'],o['z_suggested'],o['right_z_already_in_ned'],o['other_spectrum_disagrees'],o['confirmed_by_public_spectrum'])
with open(r'DATA\drafts\ned_quasar_redshifts.csv','w',newline='',encoding='utf8') as g:
    w=csv.DictWriter(g,fieldnames=list(P[0])); w.writeheader(); w.writerows(P)
json.dump(P,open('nedP.json','w'))
