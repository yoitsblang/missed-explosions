import json,csv
G=json.load(open('good.json')); g=json.load(open('g4.json')); BAD={'ZTF17aaabzgh':'young star','ZTF19acbvela':'young star','ZTF18actqvcu':'bright ordinary star','ZTF18acuqsvj':'bright ordinary star','ZTF19aashmrj':'pulsating star','ZTF18abjpdos':'pulsating star','ZTF19aaeoxxc':'pulsating star','ZTF20acalagj':'active core','ZTF19adcxbii':'double name of ZTF19aaybjkm','ZTF20aaiggpu':'in VSX','ZTF18abolwln':'beside bright star'}
O=[]
for x in G:
    if x['o'] in BAD: continue
    r=sorted(g.get(x['o'],[]),key=lambda r:float(r['s'])); r=r[0] if r else {}; f=lambda k:round(float(r[k]),3) if r.get(k) else None
    x.update(sid=r.get('source_id'),G=f('m'),bp=f('b'),rp=f('r'),plx=f('plx'),pe=f('pe'),pm=f('pm'),cl=r.get('cl')); O.append(x)
O.sort(key=lambda x:-x['nob']); json.dump(O,open('cv2.json','w')); w=csv.writer(open('new_cv_v2.csv','w',newline='')); w.writerow('ztf ra dec gal_lat outbursts_1mag episodes peak_mag biggest_change g_minus_r_bright gaia_dr4 G parallax parallax_error gaia_class'.split())
for x in O: w.writerow([x['o'],round(x['ra'],5),round(x['dec'],5),x['b'],x['nob'],x['ep'],x['pk'],x['amp'],x['gr'],x['sid'],x['G'],x['plx'],x['pe'],x['cl']])
print(len(O),sum(x['cl']=='CV' for x in O))
