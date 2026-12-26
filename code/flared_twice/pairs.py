import json,csv,io,zipfile,math,urllib.request,glob
R={r['o']:r for r in json.load(open('twsel.json'))}
S='ZTF19aalbqbg ZTF19aafmytc ZTF18abxjinz ZTF18abdgwvs ZTF21aagupbq ZTF19aawsrra ZTF21abdtezl ZTF20acimzuq ZTF19adcbhxn ZTF19acyfjrg'.split()
T=[]; z=zipfile.ZipFile('../../sn/tns/full.zip'); f=io.TextIOWrapper(z.open(z.namelist()[0]),encoding='utf8'); f.readline()
for r in csv.DictReader(f): T.append((float(r['ra']),float(r['declination']),r['name_prefix']+' '+r['name'],r['type'],r['discoverydate'][:10],r['internal_names'],r['reporting_group']))
N=[]
for p in('list','possible','left_out'):
    for r in csv.DictReader(open(f'../out/{p}.csv',encoding='utf8')): N.append((float(r['ra_deg']),float(r['dec_deg']),p,r['ztf_object'],r.get('note') or r.get('why') or r.get('reason') or ''))
LV=json.load(open('../left.json')); J=json.load(open('../judged.json'))
sep=lambda a,b,c,d:3600*math.hypot((a-c)*math.cos(math.radians(b)),b-d)
for o in S:
    a,b=R[o]['ra'],R[o]['de']; print('##',o,round(a,5),round(b,5),[(x[0],x[1]) for x in R[o]['fl']])
    print('   TNS',[(t[2:],round(sep(a,b,t[0],t[1]),1)) for t in T if abs(t[1]-b)<.0015 and sep(a,b,t[0],t[1])<5]); print('   mine',[(n[2:],round(sep(a,b,n[0],n[1]),1)) for n in N if abs(n[1]-b)<.0015 and sep(a,b,n[0],n[1])<5],'judged',J.get(o) and {k:J[o][k] for k in list(J[o])[:12]})
    j=json.load(urllib.request.urlopen(urllib.request.Request(f"https://api.alerce.online/ztf/v1/objects?ra={a}&dec={b}&radius=4",headers={'User-Agent':'research script'}),timeout=60)); print('   alerts',[(x['oid'],x['ndet'],round(2018+(x['firstmjd']-58119)/365.25,2),round(2018+(x['lastmjd']-58119)/365.25,2),round(sep(a,b,x['meanra'],x['meandec']),1)) for x in j['items']])
