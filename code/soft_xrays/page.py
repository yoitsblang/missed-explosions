# soft_xrays page: list.csv, flashes.csv, README.md from the data files -> out/
import json,csv,math,collections
from scipy.stats import fisher_exact
T=json.load(open('tab.json')); S={r['n']:r for r in json.load(open('sel.json'))}; C2=json.load(open('chk2.json')); P=json.load(open('pz.json')); SH=json.load(open('share.json'))
for t in T:
    if t['n'].split('J')[1][:6] in ('044637','081317','093642'): t['known']=True   # AT 2019qiz, AT 2019azh (known torn stars), J0936 = eRASSt J093641.9+111347 (eROSITA team, ATel 14668, Chandra)
C=json.load(open('ctl.json')); nC=len(C); hit=[x for v in C.values() for x in v if x[1]>=5 and x[3]-x[2]<200]; north=[t for t in T if t['dec']>-28 and t['r']<21 and not t['known']]
fp=fisher_exact([[2,len(north)-2],[len(hit),nC-len(hit)]],alternative='greater')[1]; print('control',nC,'hits',hit,'north unknown',len(north),'p',fp)
U=[t for t in T if not t['known'] and t['chance']<.01]; print('list',len(U))
CAUT={'064835':3.3e-4,'051530':5.1e-8,'050153':1.2e-3,'093642':2.8e-3,'204948':3.9e-3,'043409':1.3e-2,'031150':7.5e-2}
NOTE={'064835':'also a blue flash of the core in February 2021','041516':'X-rays flagged by the eROSITA team in March 2021 (eRASSt J041517-192920, looked at with Swift); also a blue flash of the core from September 2020 on (ZTF20acfwvmb)','072712':'also a faint blue flash of the core, October 2019 to February 2020, no ZTF alert','094456':'SN 2020acct, a known supernova, lies 9 arcsec from the core','093041':'also a blue flash of the core, November 2020 (ZTF20acqhbqj)','051530':'flagged by the eROSITA team in March 2021 (eRASSt J051530-620230, looked at with Swift); 8 degrees from the Large Magellanic Cloud: a white dwarf there is possible','093642':'SDSS spectrum of 2004: old galaxy, no sign of an active core; heavy black hole expected (star speeds 298 km/s)','135611':'AT 2014jc (Gaia, December 2014, registered by Deepnil Ray) lies on the core','133901':'a probable supernova (ZTF20acpilkt) flashed 1.1 arcsec beside the core'}
rows=[]
for t in U:
    k=t['n'].split('J')[1]; r=S[t['n']]; c=C2.get(k,{}); n=[NOTE[k[:6]]] if k[:6] in NOTE else []
    if c.get('rosat') and c['rosat']!='ERR': n.append('a ROSAT source of 1990 lies within 45 arcsec: may be a lasting source')
    if c.get('swift') and c['swift']!='ERR': n.append('also in the list of the Swift X-ray telescope')
    if c.get('slew') and c['slew']!='ERR': n.append('also in the XMM slew list')
    if c.get('milliquas') and c['milliquas']!='ERR': n.append('in Milliquas')
    w=c.get('catwise'); w=w[0] if w and w!='ERR' else {}
    b=r['b']; rows.append(dict(xray_source=t['n'],galaxy_ra_deg='%.5f'%t['ra'],galaxy_dec_deg='%.5f'%t['dec'],xray_ra_deg='%.5f'%r['ra'],xray_dec_deg='%.5f'%r['dec'],xray_error_arcsec='%.1f'%r['err'],xray_to_galaxy_arcsec='%.1f'%t['sep'],counts_all_three_scans=round(t['counts']),counts_first_scan=round(t['c1']) if t['c1'] else 'not seen',counts_02_05_keV=round(b[0],1),counts_05_1_keV=round(b[1],1),counts_1_2_keV=round(b[2],1),counts_2_5_keV=round(b[3],1),chance_that_a_steady_source_looks_like_this='%.1g'%max(t['p0'],CAUT.get(k[:6],0)),galaxy_r_mag='%.1f'%t['r'],redshift='%.3f'%t['z'] if t['z']>0 else '',redshift_kind=t['kind'] if t['z']>0 else '',galaxy_true_brightness_r='%.1f'%t['Mr'] if t['z']>0 else '',xray_power_later_scans_erg_s='%.0e'%t['L'] if t['z']>0 and t['L']>0 else '',infrared_W1_minus_W2='%.2f'%(float(w['w1mpro'])-float(w['w2mpro'])) if w.get('w1mpro') and w.get('w2mpro') else '%.2f'%(t['W']+.64) if t['W'] is not None else '',chance_of_a_wrong_galaxy='%.1g'%t['chance'],note='; '.join(n)))
rows.sort(key=lambda r:(float(r['chance_that_a_steady_source_looks_like_this'])))
w=csv.DictWriter(open('out/list.csv','w',newline='',encoding='utf8'),rows[0].keys()); w.writeheader(); w.writerows(rows)
A=json.load(open('dq/auto/064835.7-482657.json'))['bands']; w=csv.writer(open('out/j0648_photos.csv','w',newline='')); w.writerow(('photo','filter','seconds','sharpness_arcsec','change_of_the_core','scatter_of_stars','file'))
for b in 'gri':
    for r in sorted(A[b],key=lambda r:r['t']): w.writerow((r['t'],b,r['exp'],r['seeing'],'%+.3f'%r['change'],'%.3f'%r['star_sc'] if r['star_sc'] else '',r['file']))
json.dump(dict(nC=nC,hit=len(hit),north=len(north),p=fp,list=len(rows),zero=sum(r['counts_first_scan']=='not seen' for r in rows)),open('page_num.json','w')); print(json.load(open('page_num.json'))); print([ (r['xray_source'][7:],r['note']) for r in rows if r['note']])
