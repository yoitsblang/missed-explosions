import csv,datetime as dt
O='../../'
r=list(csv.DictReader(open('../gemini/G21_pairs.csv',encoding='utf8'))); by={(x['name_a'],x['name_b']):x for x in r}
K={'SN 2025ewa':'','SN 2021glv':'','SN 2017cms':'noted by the finders (register, 2017)','SN 2026rcf':'AstroNote 2026-220','SN 2026qbr':'','SN 2026aadx':'Wikipedia','SN 2026abu':'','SN 2021aaqg':'','SN 2026nph':'','SN 2020ksl':'Dhawan+ 2024, Graham+ 2022','SN 2018aej':'Bishop, double supernovae','SN 2026acwe':'','AT 2024nqr':'AstroNote 2024-204','SN 2024gzk':'Wikipedia (Arp 299, two galaxies merging)','SN 2019ejj':'Gill+ 2022','SN 2025wej':'','SN 2026amc':'','SN 2020ofj':'noted by the classifiers (2020)','SN 2019bvs':'Graham+ 2022','SN 2026bzj':'','SN 2025dzq':'','SN 2021fpn':'AstroNote 2021-118 (two galaxies touching)','SN 2022bn':'AstroNote 2022-5','SN 2016bfv':'Bishop, double supernovae','SN 2024myf':'','SN 2026yum':'Z. Levay, picture','SN 2022ec':'AstroNote 2022-5','SN 2019gip':'Graham+ 2022','SN 2016iae':'Tartaglia+ 2018','SN 2021do':'G. Masi, Virtual Telescope 2021','SN 2019sik':'Graham+ 2022, Kelsey 2023, Dhawan+ 2024','SN 2020sjo':'Kelsey 2023, Dhawan+ 2024','SN 2021zyu':''}
short=lambda t:t.replace('SN ','').split(' (')[0].replace('-like','').strip()
L=lambda n:f"[{n}](https://www.wis-tns.org/object/{n.split()[1]})"
T=[];U=[]
for x in r:
    v=x['referee_verdict']
    if v.startswith(('CONFIRMED_ONE','ALREADY','BORDER','MISSED')): T.append(x)
    elif v.startswith(('STRONG_','SPARSE_UNTYPED','GENUINE','PLAUSIBLE','CANDIDATE_ONE','PUBLISHED_ONE')) and 'STAR' not in x['host_galaxy']: U.append(x)
gal=lambda h:h.split(' (')[0].split(' = ')[0].split(' / ')[0].split(' interacting')[0]
T.sort(key=lambda x:float(x['dt_disc_days']))
rows=[];cs=[]
for x in T:
    a,b=x['name_a'],x['name_b'];ta,tb=short(x['type_a_audited']),short(x['type_b_audited']);d=float(x['dt_disc_days']);k=x['proj_kpc'];w=K[a]
    rows.append(f"| {L(a)} | {ta} | {L(b)} | {tb} | {d:.0f} | {float(x['sep_arcsec']):.1f}″ | {gal(x['host_galaxy'])} | {w or 'none found'} |");cs.append((a,ta,b,tb,f'{d:.1f}',x['sep_arcsec'],k,gal(x['host_galaxy']),x['host_z'],w or 'none found'))
w=csv.writer(open(O+'both_types_known.csv','w',newline='',encoding='utf8'));w.writerow(['name_1','type_1','name_2','type_2','days_between_discoveries','arcsec','kpc','galaxy','redshift','written_about_as_a_pair']);w.writerows(cs)
w=csv.writer(open(O+'second_one_never_typed.csv','w',newline='',encoding='utf8'));w.writerow(['name_1','type_1','name_2','type_2','days_between_discoveries','arcsec','galaxy','remark'])
rem={'STRONG_PHOTOMETRIC_IA_IA_TWIN':'light curve like a type Ia','GENUINE_SECOND_SN_NOT_IA':'42-day plateau: looks like type II-P','PLAUSIBLE_PHOTOMETRIC_IA_NUCLEAR_CAVEAT':'red light only, 0.6 arcsec from the core','PUBLISHED_ONE_TYPED_SIBLING':'Graham+ 2022','STRONG_UNTYPED_SIBLING_CANDIDATE':'both well measured','SPARSE_UNTYPED_SIBLING_CANDIDATE':'few points','CANDIDATE_ONE_TYPED_SIBLING':'few points'}
for x in sorted(U,key=lambda x:list(rem).index(x['referee_verdict'])): w.writerow([x['name_a'],short(x['type_a_tns']),x['name_b'],short(x['type_b_tns']),x['dt_disc_days'],x['sep_arcsec'],gal(x['host_galaxy']),rem[x['referee_verdict']]])
g=len({gal(x['host_galaxy']) for x in T});new=sum(1 for x in T if not K[x['name_a']]);ia=[x for x in T if short(x['type_a_audited']).startswith('Ia') and short(x['type_b_audited']).startswith('Ia')]
print(len(T),'pairs',g,'galaxies; no joint mention',new,'Ia+Ia',len(ia),[x['name_a'] for x in ia],'untyped',len(U),sum(x['referee_verdict'].startswith('STRONG') for x in U))
open('two_rows.txt','w',encoding='utf8').write('\n'.join(rows))
