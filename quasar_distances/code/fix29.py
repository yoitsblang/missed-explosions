import json,csv,math,collections
P=r'REPO\quasar_distances\corrected_quasars.csv'
R=list(csv.DictReader(open(P,encoding='utf8'))); S=json.load(open('simbad.json')); Z=json.load(open('nedzall.json'))
K=list(R[0])
for r in R:
    a,d=float(r['ra']),float(r['dec']); zn=float(r['z_new'])
    m=[s for s in S if abs(float(s['dec'])-d)<.001 and abs((float(s['ra'])-a)*math.cos(math.radians(d)))<.001 and s['rvz_redshift']]
    r['z_SIMBAD']=' / '.join('%.4f (%s)'%(float(s['rvz_redshift']),'Gaia DR3' if s['rvz_bibcode']=='2022yCat.1356....0G' else s['rvz_bibcode']) for s in m)
    r['_g']=any(s['rvz_bibcode']=='2022yCat.1356....0G' and abs(float(s['rvz_redshift'])-zn)/(1+zn)<.05 for s in m)
    if r['name']=='WEE 34': r['right_value_known_before_from']='Krogager and others 2015 (z 1.10, broad absorption); DESI program says 0.532'
    if r['name']=='LAMOSTJ011410.95+411917.8': r['right_value_known_before_from']='2015RAA....15.1438H (z 1.91)'
    if r['name']=='UVQSJ231955.47-554208.1': r['right_value_known_before_from']='2016A&A...592A...5F (z 1.34)'
p=[r for r in R if r['certainty']=='proven']; n=[r for r in p if not r['right_value_known_before_from']]
def nedbad(r):
    L=Z.get(r['name']); 
    if not L: return None
    f=[x for x in L if x['Fiducial']=='1'] or L[:1]
    return abs(float(f[0]['Redshift (z)'])-float(r['z_new']))/(1+float(r['z_new']))>.03
print('proven',len(p),'no real spectrum with right value',len(n),'of these: Gaia DR3 value in SIMBAD right',sum(r['_g'] for r in n),'neither',sum(not r['_g'] for r in n))
print('NED wrong of all proven',sum(nedbad(r) is True for r in p),'of the no-spectrum ones',sum(nedbad(r) is True for r in n),'NED none',sum(nedbad(r) is None for r in n))
print('NED two objects',[ (r['name'],nedbad(r)) for r in p if r['name'] in('Q 0100-327','DESJ230329.90-484430.5')])
sb=[r for r in n if r['z_SIMBAD'] and not r['_g']]; print('SIMBAD wrong for',len(sb),len([r for r in p if r['z_SIMBAD'] and abs(float(r['z_SIMBAD'].split()[0])-float(r['z_new']))/(1+float(r['z_new']))>.05]))
i=K.index('z_NED')+1; K2=K[:i]+['z_SIMBAD']+K[i:]
with open(P,'w',newline='',encoding='utf8') as g:
    w=csv.DictWriter(g,fieldnames=K2,extrasaction='ignore'); w.writeheader(); w.writerows(R)
