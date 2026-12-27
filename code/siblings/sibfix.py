# corrections of 27 Dec 2026 to siblings/families.csv: host names and redshifts asked from NED, dust, distances recomputed
import csv,json,math
P='../../siblings/families.csv'; R=list(csv.DictReader(open(P,encoding='utf8'))); D=json.load(open('./sibdust.json')); N=json.load(open('./sibned.json'))
HOST={'S79':'UGC 02270','S1':'UGC 10759','S32':'ESO 263- G 004','S115':'WISEA J215049.70-735534.6','S152':'CGCG 244-017','S119':'IRAS F20454-0841','H115':'WISEA J224107.09+265036.7','H159':'WISEA J094046.61+602311.6','H190':'WISEA J003118.71+263536.5','ZTF20abjwvak':'WISEA J182702.79+231945.7','ZTF18abskuxt':'WISEA J225816.78+311043.0','H110':'2MASX J15420000+4735296','ZTF22abyotcf':'LCRS B143906.8-121701','ZTF19aavnzpv':'WISEA J111611.24+712650.3','ZTF23aagwfum':'WISEA J222644.68+171920.8','ZTF21abbukgg':'2MASS J00445557+4702086','H48':'2MASX J23583453+4723498','S104':'VII Zw 285'}
ALT={'S152':'CGCG 244-017','S129':'SDSS 588007004699754737','S119':'6dF J2048066-083005'}
def dist(z):   # flat LCDM 70, 0.3
    n=400; s=0
    for i in range(n): zz=z*(i+.5)/n; s+=1/math.sqrt(.3*(1+zz)**3+.7)
    dc=299792.458/70*s*z/n; return dc*(1+z),dc/(1+z)
out=[]
for r in R:
    k=r['our_object']; g=HOST.get(k,r['galaxy']); L={x[0]:x for x in N[k]}; h=L.get(ALT.get(k,g)) or L.get(g); z='';kind=''
    if h and h[2]: z=float(h[2]); kind='estimated' if h[3].startswith('P') else 'measured'
    if not z and r['redshift']: z=float(r['redshift']); kind='measured'
    r['galaxy']=g; dust=round(D[k]*2.36 if not k.startswith('ZTF') else D[k]*2.285,2); r['dust_magnitudes']=dust
    r['redshift']=f'{z:.4f}' if z else ''; r['redshift_kind']=kind; r['redshift_from']=('NED' if h and h[2] else r['redshift_from']) if z else ''
    if z:
        dl,da=dist(z); kpc=float(r['separation_arcsec'])/206264.8*da*1e3; r['separation_kpc']=round(kpc,1); m=r['magnitude']; r['true_brightness_of_ours']=round(float(m)-5*math.log10(dl*1e5)-dust,1) if m else ''
    else: r['separation_kpc']=''; r['true_brightness_of_ours']=''
    r['also_in']='Garretson 2021' if k=='ZTF20abjwvak' else ''
    out.append(r); print(k,'|',r['galaxy'],'|',r['redshift'],kind,'|',r['separation_kpc'],'kpc |',r['magnitude'],r['true_brightness_of_ours'],'dust',dust)
F=list(R[0].keys()); w=csv.DictWriter(open(P,'w',newline='',encoding='utf8'),F); w.writeheader(); w.writerows(out)
