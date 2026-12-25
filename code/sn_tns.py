# all candidates against the full public list of the Transient Name Server (tns/full.zip) -> tns_hit.json {id:[[arcsec,name,type,date,mag,reporters,internal,days from our brightest visit]]}
import zipfile,io,csv,json,math,datetime,numpy as np; csv.field_size_limit(10**9)
z=zipfile.ZipFile('F:/Clusters/nova/sn/tns/full.zip'); f=io.TextIOWrapper(z.open(z.namelist()[0]),encoding='utf8',errors='replace'); print('list made',f.readline().strip()); R=[r for r in csv.DictReader(f) if r['ra']]; print(len(R),'objects')
R.sort(key=lambda r:float(r['declination'])); D=np.array([float(r['declination']) for r in R]); A=np.array([float(r['ra']) for r in R])
C=json.load(open('F:/Clusters/nova/sn/cand.json')); L=[(c['id'],c['ra'],c['dec']) for c in C]+[('5369457719932938880',176.03201,-52.21005),('5843625407951388672',200.26901,-70.75295)]
T={x['id']:x for x in json.load(open('F:/Clusters/nova/sn/table.json'))}; H={}
for i,a,d in L:
    p,q=np.searchsorted(D,[d-30/3600,d+30/3600]); s=np.hypot(((A[p:q]-a+180)%360-180)*math.cos(math.radians(d)),D[p:q]-d)*3600
    for k in np.nonzero(s<30)[0]:
        r=R[p+k]; H.setdefault(i,[]).append([round(float(s[k]),1),r['name_prefix']+' '+r['name'],r['type'],r['discoverydate'][:10],r['discoverymag'],r['reporters'][:60],r['internal_names'][:60],r['creationdate'][:10]])
json.dump(H,open('F:/Clusters/nova/sn/tns_hit.json','w')); print('with something within 30"',len(H))
if __name__=='__main__':
    nm=json.load(open('F:/Clusters/nova/sn/names.json'))
    for i in sorted([i for i in H if i in nm],key=lambda i:int(nm[i][1:])): print(nm[i],i,H[i])
    yr=lambda s:int(s[:4])
    g={c['id']:c for c in C}; same=lambda i:[h for h in H.get(i,[]) if h[0]<3 and yr(h[3])<=2021]
    for l,q in(('near big galaxy, in my lists',lambda c:c['gal'] and c['known']),('near big galaxy, unlisted',lambda c:c['gal'] and not c['known']),('far, |b|>20, in lists',lambda c:not c['gal'] and c['known'] and abs(c['b'])>20),('far, |b|>20, unlisted',lambda c:not c['gal'] and not c['known'] and abs(c['b'])>20),('far, |b|<20, unlisted',lambda c:not c['gal'] and not c['known'] and abs(c['b'])<=20)):
        S=[c for c in C if q(c)]; h=[c for c in S if same(c['id'])]; rec=[c for c in h if all(x[7]>='2026-12-01' for x in same(c['id']))]; print(l,len(S),'registered',len(h),'of them only this month',len(rec))
