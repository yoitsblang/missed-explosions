import csv,sys,json
D4=json.load(open('dr4ids.json'))   # ztf -> Gaia DR4 [number, label, distance, parallax, error], by place
R=list(csv.DictReader(open('../../gemini/G19_result.csv',encoding='utf-8')));g=sys.argv[1]
ST={'ZTF18aapsloa':'infrared list of possible young stars (Marton 2016), not as a variable','ZTF19aaqwqtj':'Schwope and others, arXiv 2607.28066 (July 2026), dwarf nova candidate 1eRASS J101942.7-263136; ATLAS variable stars (Heinze 2018), marked dubious; on a TESS target list','ZTF18acfdnqs':'ATLAS variable stars (Heinze 2018), marked dubious','ZTF19aayycdr':'very likely V1659 Oph (Plaut 1968), wrong position and type in GCVS and VSX'}
for z in('ZTF22aatpcei','ZTF20aacdugl','ZTF19aakzitx','ZTF21acabijj'): ST[z]='Skydex, 11 December 2026 (green-notes)'
UN={'ZTF19aayrfpq':'small fast outbursts','ZTF18abjhatv':'slow and red, may be another kind of star','ZTF18abignug':'long bright phases','ZTF18aagqibq':'long bright phases, small outbursts','ZTF18aapsloa':'1.14 arcsec beside a star 13 times brighter; outbursts real, kind of star open'}
w=csv.writer(open(g,'w',newline='',encoding='utf-8'));w.writerow('ztf ra dec gaia_dr4_id gaia_dr3_id gaia_g_mag brightest_mag amplitude_mag outbursts_seen typical_gap_days longest_days parallax_mas parallax_error_mas gaia_dr4_automatic_label sure earlier_list remark'.split());n=0
for r in sorted(R,key=lambda r:float(r['ra_deg'])):
    z=r['ztf_id'];assert (r['on_any_prior_list']=='yes')==(z in ST),z;n+=z not in ST
    w.writerow([z,r['ra_deg'],r['dec_deg'],D4[z][0] if D4.get(z) else '',r['gaia_dr3_id'],r['g_mag'],r['brightest_mag'],r['amplitude_mag'],r['n_outbursts'],r['cycle_days'],r['longest_days'],r['plx_mas'],r['plx_err_mas'],(D4[z][1] or '') if D4.get(z) else '','unclear' if z in UN else 'probable',ST.get(z,'none found'),UN.get(z,'')])
print(len(R),n,'no list;',sum(r['gaia_dr4_class']=='CV' for r in R),'gaia CV;',sum(r['gaia_dr4_class']=='CV' and r['ztf_id'] not in ST for r in R),'of the unlisted;',len(UN),'unclear',sum(z in ST for z in UN))
