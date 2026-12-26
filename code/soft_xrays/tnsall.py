# all 65 list places + the flash galaxies against the FULL register (classified ones too), 8 arcsec
import csv,io,zipfile,numpy as np
z=zipfile.ZipFile('/Clusters/nova/sn/tns/full.zip'.replace('/Clusters','F:/Clusters')); n=[x for x in z.namelist() if x.endswith('.csv')][0]
f=io.TextIOWrapper(z.open(n),encoding='utf8'); a=f.readline(); print(a.strip()[:60])
if a.count(',')>5: f.seek(0)
R=[(r['name_prefix'],r['name'],float(r['ra']),float(r['declination']),r['type'],r['discoverydate'][:10],r['reporting_group'],r['internal_names'],r['discoverymag'],r['redshift']) for r in csv.DictReader(f)]; print(len(R))
ra=np.array([r[2] for r in R]); de=np.array([r[3] for r in R])
G=[(g['xray_source'],float(g['galaxy_ra_deg']),float(g['galaxy_dec_deg'])) for g in csv.DictReader(open('out/list.csv',encoding='utf8'))]
for s,a,d in G:
    q=3600*np.hypot((ra-a)*np.cos(np.radians(d)),de-d)
    for i in np.where(q<60)[0]: print(s,'%.1f"'%q[i],R[i][0],R[i][1],*R[i][4:])
