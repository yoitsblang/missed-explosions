import csv,json,time;from gq import q
P={}
for f in('reviews_2026-12-25-edge-on-appointments_excluded.csv','reviews_2026-12-26-wide-appointments_excluded.csv'):
    for r in csv.DictReader(open('zen/snow/'+f,encoding='utf8')):
        g=1 if r['outcome'].startswith('plausible') else 2 if r['outcome'].startswith('held') else 0
        if g and r['gaia_dr4'].isdigit() and r['epoch_btjd']: P[r['gaia_dr4']]=dict(g=g,tic=r['tic'],P=r['period_days'],PG=r['gaia_period_days'],T=float(r['epoch_btjd'])+56999.5,d=float(r['depth_ppt'] or 0)/1000,D=float(r['duration_h'] or 0)/24,note=r['note'],lim=r['limit'])
print(len(P),'with epoch');L=list(P);O={}
for a in range(0,len(L),60):
    s=','.join(L[a:a+60])
    for k in range(40):
        r=q(f'select s.source_id,s.ra,s.dec,s.phot_g_mean_mag,o.period,o.period_error,o.eccentricity,o.solution_type,o.significance from gaiadr4.gaia_source as s left join gaiadr4.nss_two_body_orbit as o on s.source_id=o.source_id where s.source_id in ({s})')
        if not r.startswith('ERR'): break
        time.sleep(15)
    for x in csv.DictReader(r.splitlines()): O.setdefault(x['source_id'],[]).append(x)
    print(a,len(O),flush=True)
json.dump(dict(P=P,O=O),open('e3.json','w'));print('E3GET',len(O))
