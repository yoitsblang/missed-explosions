# every survey photo (DECam / Bok / Mosaic) that covers each event: exps.py <seconds> -> expo.json {id:[[filter,expnum,ccd,exptime,year,layer]]}; prints the ones taken while the event was visible
import json,re,time,sys,os,urllib.request
P='F:/Clusters/nova/sn/'; T={x['id']:x for x in json.load(open(P+'table.json'))}; F={x['id']:x for x in json.load(open(P+'far_ok.json'))}; N=json.load(open(P+'names.json')); ex={'5369457719932938880':(176.03201,-52.21005),'5843625407951388672':(200.26901,-70.75295)}
f=P+'expo.json'; O=json.load(open(f)) if os.path.exists(f) else {}; t0=time.time(); import csv
L=[(r['gaia_dr4'],float(r['ra_deg']),float(r['dec_deg'])) for r in csv.DictReader(open('C:/Users/HP-Omen/Documents/Sky Hunt/missed-explosions/supernovae/list.csv',encoding='utf8'))]+[(i,x['ra'],x['dec']) for i,x in F.items()]
LC={}; [LC.setdefault(r['gaia_dr4'],[]).append((float(r['decimal_year']),float(r['G']))) for r in csv.DictReader(open('C:/Users/HP-Omen/Documents/Sky Hunt/missed-explosions/supernovae/light_curves.csv'))]; LC.update({i:[(v[0],v[1]) for v in x['V']] for i,x in F.items()})
for i,a,d in L:
    lay=(['ls-dr10'] if d<33 else [])+(['ls-dr9-north'] if d>31 else [])
    if i in O or time.time()-t0>float(sys.argv[1]): continue
    R=[]; ok=True
    for l in lay:
        for k in range(3):
            try: s=urllib.request.urlopen(urllib.request.Request(f'https://www.legacysurvey.org/viewer/exposures/?ra={a:.5f}&dec={d:.5f}&layer={l}&size=60',headers={'User-Agent':'research script'}),timeout=60).read().decode(); break
            except Exception as e:
                if '500' in repr(e): s=''; break
                s=None; print(i,l,repr(e)[:60],flush=True); time.sleep(20)
        time.sleep(5)
        if s is None: ok=False; continue
        for m in re.finditer(r'>(decam|90prime|mosaic) (\w+) (\d+) (\w+)</a>, ([\d.]+) sec.*?= MJD ([\d.]+)\)',s,re.S): R.append([m[2],int(m[3]),m[4],float(m[5]),round(2000+(float(m[6])-51544.5)/365.25,4),l,m[1]])
    if ok: O[i]=R; json.dump(O,open(f,'w'))
    V=LC[i]; h=[(q[0],q[4]) for q in R if V[0][0]-.12<q[4]<V[-1][0]+.25]; print(N.get(i,'far'),i,len(R),'DURING' if h else '',h[:8],'G',[(round(v[0],2),round(v[1],1)) for v in V[:1]+V[-1:]] if h else '',round(time.time()-t0),flush=True)
print('END',len(O),flush=True)
