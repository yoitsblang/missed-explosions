import csv,json,collections
P='WORK/jets_27_line_check.csv'; R=list(csv.DictReader(open(P,encoding='utf8'))); D=json.load(open('desitest.json')); B=json.load(open('bk.json')); out=[]
assert 'EW_FeII2344' in R[0], 'already converted'
json.dump(R,open('line_check_first.json','w'))
nosv=('J1756.3+5522','J1322.3-0606')
for r in R:
    n=r['fermi_name']; d=D.get(n); m=B[n]['matches'][0]; use=d and d['S']>5
    f=r['verdict'].startswith('Mg II pair and'); mg=lambda k:d['F'][k][0]/d['F'][k][1]
    firm=f or (use and min(mg('MgII2796'),mg('MgII2804'))>=5)
    v='firm' if firm else 'doubtful' if n=='J1322.3-0606' else 'likely'
    q=dict(fermi_name=n,sdss_id=r['sdss_id'],sdss_file=r['sdss_file'],desi_dr1_targetid="'"+r['desi_dr1_targetid'] if r['desi_dr1_targetid'] else '',table_redshift=r['table_redshift'],gas_redshift_sdssv=r['gas_at_redshift'] if n not in nosv else '',joint_sigma_sdssv=r['joint_significance'] if n not in nosv else '',gas_redshift_desi=d['z'] if use else '',joint_sigma_desi=d['S'] if use else '',bzcat_redshift=m['bz_z'] or '',verdict=v)
    for k in r:
        if k.startswith(('EW_','err_','EWnear_','errnear_')): q[k+'_sdssv']=r[k]
    for k in ('MgII2796','MgII2804','FeII2344','FeII2383','FeII2600'):
        e=d['F'].get(k) if use else None; q['EW_'+k+'_desi']='%.2f'%e[0] if e else ''; q['err_'+k+'_desi']='%.2f'%e[1] if e else ''
    out.append(q)
with open(P,'w',newline='',encoding='utf8') as fh:
    w=csv.DictWriter(fh,out[0].keys()); w.writeheader(); w.writerows(out)
print(collections.Counter(q['verdict'] for q in out),[(q['fermi_name'],q['verdict']) for q in out if q['verdict']!='firm'],'SV pair+FeII',sum(r['verdict'].startswith('Mg II pair and') for r in R))
print('DESI',[(q['fermi_name'],q['gas_redshift_sdssv'],q['gas_redshift_desi']) for q in out if q['joint_sigma_desi']!=''])
print('missing ids',[q['fermi_name'] for q in out if not q['sdss_id'] or not q['sdss_file']], 'desi ids',sum(bool(q['desi_dr1_targetid']) for q in out))
