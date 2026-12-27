# every register entry with its time -> ent.npz
import zipfile,io,csv,numpy as np,datetime as dt,json
z=zipfile.ZipFile('../../sn/tns/full.zip'); h=io.TextIOWrapper(z.open(z.namelist()[0]),encoding='utf8',errors='replace'); h.readline(); R=[]; M=[]
for r in csv.DictReader(h):
    try: t=dt.datetime.strptime(r['discoverydate'][:19],'%Y-%m-%d %H:%M:%S'); a,d=float(r['ra']),float(r['declination'])
    except ValueError: continue
    jd=(t-dt.datetime(2000,1,1,12)).total_seconds()/86400+2451545.0
    if jd<2456520: continue
    m=float(r['discoverymag']) if r['discoverymag'] else 99
    R.append((jd,a,d,m)); M.append([r['name_prefix']+' '+r['name'],r['type'],r['source_group'],r['reporting_group'],r['discoverydate'],r['filter'],r['internal_names'][:60],r['creationdate'][:10]])
np.savez('ent.npz',e=np.array(R)); json.dump(M,open('ent.json','w')); print(len(R)); import collections; print(collections.Counter(m[2] for m in M).most_common(25)); print(sum(m[4][11:19]=='00:00:00' for m in M))
