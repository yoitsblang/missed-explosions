# wide match (default 200") of events in <csv name,ra,dec,brightest> with the register, Open Supernova Catalog, Rochester pages; only entries from -200 to +400 days around the brightest visit
import csv,json,math,re,sys,zipfile,io,datetime,glob
P='F:/Clusters/nova/sn/'; ev=[(r['name'],float(r['ra']),float(r['dec']),datetime.date.fromisoformat(r['brightest'])) for r in csv.DictReader(open(sys.argv[1]))]; R=float(sys.argv[2]) if len(sys.argv)>2 else 200
B={}; [B.setdefault(int(math.floor(e[2]*10))+k,[]).append(e) for e in ev for k in(-1,0,1)]
def hit(src,a,d,t,l):
    for n,ra,de,b in B.get(int(math.floor(d*10)),()):
        x=math.hypot(((a-ra+180)%360-180)*math.cos(math.radians(de)),d-de)*3600
        if x<R:
            k=(t-b).days if t else None
            if k is None or -400<k<400: print(n,b,src,round(x,1),'"',k,'d',l)
z=zipfile.ZipFile(P+'tns/full.zip'); f=io.TextIOWrapper(z.open(z.namelist()[0]),encoding='utf8'); f.readline(); n=0
for r in csv.DictReader(f):
    n+=1
    try: hit('TNS',float(r['ra']),float(r['declination']),datetime.date.fromisoformat(r['discoverydate'][:10]),r['name_prefix']+r['name']+' '+r['type'])
    except ValueError: pass
print('TNS',n); n=0
for e in json.load(open(P+'osc/catalog.json')):
    try: a=e['ra'][0]['value'].split(':'); d=e['dec'][0]['value'].split(':'); ra=15*sum(float(x)/60**k for k,x in enumerate(a)); de=(-1 if d[0][0]=='-' else 1)*sum(abs(float(x))/60**k for k,x in enumerate(d))
    except Exception: continue
    n+=1; t=None
    try: q=(e.get('discoverdate') or e.get('maxdate'))[0]['value'].split('/'); t=datetime.date(int(q[0]),int(q[1]) if len(q)>1 else 7,int(q[2]) if len(q)>2 else 1)
    except Exception: pass
    hit('OSC',ra,de,t,e['name'])
print('OSC',n)
