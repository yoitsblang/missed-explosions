# control sample: harvested objects that TNS has WITH a spectral type
import json,glob,csv,io,zipfile,collections,random
P='F:/Clusters/nova/unrep/'; O={}
for f in glob.glob(P+'obj/*.json'):
    for x in json.load(open(f)): O[x['oid']]=x
z=zipfile.ZipFile('F:/Clusters/nova/sn/tns/full.zip'); t=io.TextIOWrapper(z.open(z.namelist()[0]),'utf8'); l=t.readline()
if 'objid' in l: t=io.TextIOWrapper(z.open(z.namelist()[0]),'utf8')
T={}
for r in csv.DictReader(t):
    for n in (r.get('internal_names') or '').replace(';',',').split(','):
        n=n.strip()
        if n.startswith('ZTF') and n in O: T[n]=(r['type'],r['redshift'],r['name'],r['name_prefix'])
G={o:v for o,v in T.items() if 15<O[o]['lastmjd']-O[o]['firstmjd']<400 and O[o]['ndet']>=10}; c=collections.Counter(v[0] or '-' for v in G.values()); print(len(O),len(T),len(G),c.most_common(50))
sn=[o for o,v in G.items() if v[0].startswith(('SN','SLSN'))]; ot=[o for o,v in G.items() if v[0] and o not in set(sn)]; un=[o for o,v in G.items() if not v[0]]; random.seed(5); print('SN',len(sn),'other',len(ot),'no type',len(un))
json.dump(dict(sn=random.sample(sn,400),other=ot,nsn=len(sn),nother=len(ot),nuntyped=len(un),T={o:G[o] for o in G},pos={o:(O[o]['meanra'],O[o]['meandec']) for o in G}),open(P+'ctl.json','w'))
