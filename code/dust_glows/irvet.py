import json,math,csv,io,zipfile,re,sys
F=[l.rstrip('\n').split('\t') for l in open('../lit/vz/flaires.tsv',encoding='utf8') if not l.startswith('#') and l.strip()]; D={d['Name'].strip():d for d in (dict(zip(F[0],x)) for x in F[3:])}
H={}
for l in open('irhunt.log',encoding='utf8'):
    if l.startswith('HIT'):
        n=re.search(r'HIT (.*?) (\d+\.\d+) (-?\d+\.\d+) z ',l); H[n.group(1)]=(float(n.group(2)),float(n.group(3)),l[l.index('season'):].strip())
sep=lambda a,b,c,d:3600*math.hypot((a-c)*math.cos(math.radians(b)),b-d)
VV=json.load(open('../../lancel.json')); AN=json.load(open('../../anil.json')); LV=json.load(open('../../left.json')); J=json.load(open('../../judged.json'))
T=[]; z=zipfile.ZipFile('../../sn/tns/full.zip'); f=io.TextIOWrapper(z.open(z.namelist()[0]),encoding='utf8'); f.readline()
for r in csv.DictReader(f): T.append((float(r['ra']),float(r['declination']),r['name_prefix']+' '+r['name'],r['type'],r['internal_names']))
f=lambda s:float(s) if s.strip() else float('nan')
O=[]
for n,(a,b,s) in H.items():
    d=D[n]; t=[(x[2],x[3],round(sep(a,b,x[0],x[1]),1)) for x in T if abs(x[1]-b)<.001 and sep(a,b,x[0],x[1])<3]; v=[(x[2],x[3]) for x in VV if sep(a,b,x[0],x[1])<2]; an=[(o,r['TNS_Name'],{k[:3]:round(float(r[k+'_prob_PRF']),2) for k in('SN','TDE','AGN') if r.get(k+'_prob_PRF')}) for o,r in AN.items() if abs(float(r['DEC'])-b)<.001 and sep(a,b,float(r['RA']),float(r['DEC']))<2]; al=[(x['oid'],x['ndet'],round(x['lastmjd']-x['firstmjd'])) for x in LV if abs(x['meandec']-b)<.001 and sep(a,b,x['meanra'],x['meandec'])<2]
    w=f(d['HW1mag'])-f(d['HW2mag']); O.append(dict(n=n,ra=a,de=b,z=d['z'].strip(),w12=round(w,2),tns=t,vv=v,an=an,al=al,mq=d['milliqtype'].strip(),sdss=d['SDSSclass'].strip(),mir=d['MirongName'].strip(),wtp=d['WTPName'].strip(),ir=round(2018+(f(d['startW1'])-58119)/365.25,2),st=f(d['strengthW1']),h=s))
json.dump(O,open('irvet.json','w')); print(len(O))
for o in O:
    if o['tns'] and '-a' not in sys.argv: continue
    print(o['n'],o['ra'],o['de'],'z',o['z'],'W12',o['w12'],'TNS',o['tns'],'vV',o['vv'],'An',o['an'],'AL',o['al'],'mq',o['mq'],o['sdss'],o['mir'],o['wtp'],'IR',o['ir'],o['st'],'\n      ',o['h'][:330])
