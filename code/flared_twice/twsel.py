import json,csv,io,zipfile,math,numpy as np
O=json.load(open('twice_unk.json')); A=json.load(open('../anil.json')); V={x[2]:x for x in json.load(open('../lancel.json'))}
S=[(o,x) for o,x in O.items() if x['nrest']>=25 and x['rest'] and min(f[1] for f in x['fl'])/x['rest']>=6 and len(x['fl'])<=3 and all(f[3]<=400 for f in x['fl'])]
T=[]; z=zipfile.ZipFile('../../sn/tns/full.zip'); f=io.TextIOWrapper(z.open(z.namelist()[0]),encoding='utf8'); f.readline()
for r in csv.DictReader(f): T.append((float(r['ra']),float(r['declination']),r['name_prefix']+' '+r['name'],r['type'],r['discoverydate'][:10]))
T.sort(key=lambda x:x[1]); D=np.array([t[1] for t in T]); R=[]
for o,x in S:
    a,b=float(A[o]['RA']),float(A[o]['DEC']); i,j=np.searchsorted(D,[b-.001,b+.001]); t=[q[2:] for q in T[i:j] if 3600*math.hypot((q[0]-a)*math.cos(math.radians(b)),q[1]-b)<2.5]
    R.append(dict(o=o,ra=a,de=b,fl=x['fl'],rest=x['rest'],nrest=x['nrest'],tns=t,p=[round(float(A[o][k]),2) if A[o].get(k) else None for k in('SN_prob_PRF','TDE_prob_PRF','AGN_prob_PRF')]))
json.dump(R,open('twsel.json','w')); print(len(R)); [print(r['o'],round(r['ra'],4),round(r['de'],4),[(f[0],f[1],f[3]) for f in r['fl']],r['rest'],r['nrest'],r['tns'],r['p']) for r in R]
