# candidates.csv measurements.csv infrared.csv for the page
import json,csv,numpy as np,ser; from irs import ir; from cand import sx
O=json.load(open('off.json')); Z=json.load(open('zlist.json')); T=json.load(open('table.json')); NEW='ZTF21abtykjw ZTF21aceftwp ZTF20abolloq ZTF19aailksu ZTF22abroeku ZTF21aaicbdb ZTF20aahjpsu ZTF21aaekiqw ZTF24aaupreu ZTF24aaqqhno ZTF19aawmgso ZTF19abdyhfe'.split()
AN='ZTF19aarnmmo ZTF22aauudjn ZTF19aaxoxod ZTF21abecozv ZTF20acehnvn ZTF20abaeuwr ZTF21aalvbfs ZTF20acpmkls ZTF22abgnfiy ZTF22aacubpe ZTF20aapdqlk ZTF18abtnfnq ZTF18abwgaek ZTF18aauefot'.split(); VV='ZTF19aarnmmo ZTF19aalxxmt ZTF19aaxoxod ZTF18abwgaek'.split(); GA='ZTF20abluzvg ZTF19aavvvza'.split(); YA=['ZTF20acehnvn']
ORD='ZTF20aapdqlk ZTF18abtnfnq ZTF18abwgaek ZTF21abtykjw ZTF19aarnmmo ZTF22aauudjn ZTF19aaxoxod ZTF21aceftwp ZTF21abecozv ZTF20abolloq ZTF20acehnvn ZTF20abluzvg ZTF19aailksu ZTF20abaeuwr ZTF19aalxxmt'.split(); ORD+=[o for o in Z if o not in ORD and o!='ZTF21acdsrxc']; assert len(ORD)==29==len(set(ORD))
D='out/'; w=csv.writer(open(D+'candidates.csv','w',newline='',encoding='utf8')); w.writerow('ztf_object ra_deg dec_deg place_j2000 distance_from_galaxy_centre_arcsec brightest_date_year brightest_green_mag brightest_green_microjansky green_to_red_ratio_at_brightest redshift redshift_kind absolute_mag_green days_above_half_brightness share_left_after_1_year in_earlier_tables'.split())
for o in ORD:
    t=T[o]; z=Z[o]; pr='; '.join(n for n,l in(('Anilkumar and others 2026',AN),('van Velzen and others 2024',VV),('Garretson and others 2021',GA),('Yang and others 2025',YA)) if o in l) or 'none found'; assert (pr=='none found')==(o in NEW)
    w.writerow([o,f"{O[o]['ra']:.6f}",f"{O[o]['dec']:.6f}",sx(O[o]['ra'],O[o]['dec']),O[o]['ps1'][0],t['year'],t['mag'],t['peak'],t.get('T peak g/r',''),z.get('z',''),{'m':'measured','e':'estimated from colours'}.get(z.get('k'),''),t.get('M',''),t['half'] or '',t.get('+1y',''),pr])
w=csv.writer(open(D+'measurements.csv','w',newline='')); w.writerow(('ztf_object','mjd','filter','extra_light_microjansky','error_microjansky','source')); n=0
S=dict(anil='Anilkumar and others 2026, averaged',irsa='ZTF public light curves, averaged',fp='own fit to ZTF photos')
for o in ORD:
    R,s=ser.get(o,10)
    for f in 'gri':
        if f in R:
            v=R[f]; lim=max(5,np.percentile(v[:,2],75)*2.5)
            for t,y,e in v:
                if e<lim: w.writerow((o,round(t,2),f,round(y,2),round(e,2),S[s])); n+=1
w=csv.writer(open(D+'infrared.csv','w',newline='')); w.writerow(('ztf_object','mjd','w1_microjansky','w1_error','w2_microjansky','w2_error')); m=0
for o in ORD:
    v=ir(o)
    if v is None: print('no infrared',o); continue
    for r in v: w.writerow((o,round(r[0],1),*[round(x,1) for x in r[1:]])); m+=1
print(n,m)
