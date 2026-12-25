# match holes with the register (full list), Open Supernova Catalog.  known.best(list of (id,ra,dec)) -> {id:[(arcsec,src,name,type,date,mag)]}
import zipfile,io,csv,json,math,collections,pickle,os,numpy as np; csv.field_size_limit(10**9)
P='F:/Clusters/nova/holes/'; S='F:/Clusters/nova/sn/'
def table():
    f=P+'known.pkl'
    if os.path.exists(f): return pickle.load(open(f,'rb'))
    T=[]; z=zipfile.ZipFile(S+'tns/full.zip'); h=io.TextIOWrapper(z.open(z.namelist()[0]),encoding='utf8',errors='replace'); h.readline()
    for r in csv.DictReader(h):
        try: T.append((float(r['declination']),float(r['ra']),'TNS',r['name_prefix']+' '+r['name'],r['type'],r['discoverydate'][:10],r['discoverymag'],r['creationdate'][:10]))
        except ValueError: pass
    for e in json.load(open(S+'osc/catalog.json')):
        try: a=e['ra'][0]['value'].split(':'); d=e['dec'][0]['value'].split(':'); ra=15*sum(float(x)/60**k for k,x in enumerate(a)); de=(-1 if d[0][0]=='-' else 1)*sum(abs(float(x))/60**k for k,x in enumerate(d))
        except Exception: continue
        q=(e.get('discoverdate') or e.get('maxdate') or [{'value':''}])[0]['value'].replace('/','-'); T.append((de,ra,'OSC',e['name'],(e.get('claimedtype') or [{'value':''}])[0]['value'],q,'',''))
    T.sort(); pickle.dump(T,open(f,'wb')); return T
def best(L,R=6):
    T=table(); D=np.array([t[0] for t in T]); A=np.array([t[1] for t in T]); H={}
    for i,a,d in L:
        p,q=np.searchsorted(D,[d-R/3600,d+R/3600]); s=np.hypot(((A[p:q]-a+180)%360-180)*math.cos(math.radians(d)),D[p:q]-d)*3600
        for k in np.nonzero(s<R)[0]: H.setdefault(i,[]).append((round(float(s[k]),2),)+T[p+k][2:])
        if i in H: H[i].sort()
    return H
