# all pairs of register entries, any type, dt<100 d: (a) <20" ; (b) <60 kpc when a redshift is known. -> near.json
import zipfile,io,csv,json,numpy as np
from datetime import datetime as DT
from scipy.spatial import cKDTree
F={x['n'] for x in json.load(open('../rocks/final.json'))}; ent=json.load(open('../rocks/ent.json')); bad={ent[n][0] for n in F}
z=zipfile.ZipFile('../sn/tns/full.zip'); f=io.TextIOWrapper(z.open(z.namelist()[0]),encoding='utf8'); f.readline(); A=[]
for r in csv.DictReader(f):
    n=r['name_prefix']+' '+r['name']
    if n in bad or r['name_prefix']=='FRB' or r['type'].startswith('FRB') or r['reporting_group'] in('JADES','TSST_COSMOS','MAGNIF','Roman','TSST_VENUS'): continue
    try: d=DT.fromisoformat(r['discoverydate'][:19]).timestamp()/86400
    except Exception: continue
    A.append((n,r['type'],float(r['ra']),float(r['declination']),float(r['redshift']) if r['redshift'] else None,d,r['discoverydate'][:10],r['discoverymag'],r['reporting_group'],r['internal_names'],r['time_received'][:10]))
a=np.radians([r[2] for r in A]); d=np.radians([r[3] for r in A]); U=np.column_stack([np.cos(d)*np.cos(a),np.cos(d)*np.sin(a),np.sin(d)]); S=206265.; t=np.array([r[5] for r in A])
zg=np.linspace(0,8,8000); dc=np.concatenate([[0],np.cumsum(299792.458/70/np.sqrt(.3*(1+(zg[1:]+zg[:-1])/2)**3+.7)*np.diff(zg))]); kpc=lambda q:np.interp(q,zg,dc)/(1+q)*1000/S
P=cKDTree(U).query_pairs(400/S,output_type='ndarray'); P=P[np.abs(t[P[:,0]]-t[P[:,1]])<100]; s=np.linalg.norm(U[P[:,0]]-U[P[:,1]],axis=1)*S; O=[]
for (i,j),q in zip(P,s):
    if t[i]>t[j]: i,j=j,i
    x,y=A[i],A[j]; zz=[w[4] for w in(x,y) if w[4] and w[4]>.001]
    if len(zz)==2 and abs(zz[0]-zz[1])>.004+.06*min(zz): continue
    D=float(q*kpc(np.mean(zz))) if zz else None
    if q<20 or (D is not None and D<60 and len(zz)==2): O.append(dict(a=x,b=y,s=float(q),D=D,z=zz,dt=float(t[j]-t[i])))
O.sort(key=lambda o:o['s']); json.dump(O,open('near.json','w')); print(len(A),len(O),sum(o['s']<20 for o in O))
ty=lambda q:bool(q) and q.startswith(('SN','SLSN','TDE'))
B=[o for o in O if ty(o['a'][1]) and ty(o['b'][1])]; print('both typed',len(B))
for o in B: print(o['a'][0],o['a'][1],o['a'][6],o['a'][7],'|',o['b'][0],o['b'][1],o['b'][6],o['b'][7],'|',f"{o['s']:.1f}\"",f"{o['D'] or 0:.0f} kpc dt {o['dt']:.0f}",o['z'],round(o['a'][2],4),round(o['a'][3],4))
