# harvest minus TNS (position 5", ZTF name) minus our own lists -> left.json
import json,glob,csv,io,zipfile,math,collections,numpy as np
from scipy.spatial import cKDTree
P='F:/Clusters/nova/unrep/'; O={}
for f in glob.glob(P+'obj*/*.json'):
    for x in json.load(open(f)): O[x['oid']]=x
z=zipfile.ZipFile('F:/Clusters/nova/sn/tns/full.zip'); t=io.TextIOWrapper(z.open(z.namelist()[0]),'utf8'); l=t.readline()
if 'objid' in l: t=io.TextIOWrapper(z.open(z.namelist()[0]),'utf8')
R=list(csv.DictReader(t)); names=set()
for r in R:
    for n in (r.get('internal_names') or '').replace(';',',').split(','):
        if n.strip().startswith('ZTF'): names.add(n.strip())
def V(a,d): a,d=np.radians(a),np.radians(d); return np.c_[np.cos(d)*np.cos(a),np.cos(d)*np.sin(a),np.sin(d)]
T=cKDTree(V(np.array([float(r['ra']) for r in R]),np.array([float(r['declination']) for r in R])))
L=list(O.values()); X=V(np.array([x['meanra'] for x in L]),np.array([x['meandec'] for x in L])); s,i=T.query(X); s=s*206265
own=[]
B='../../'
for f in ('supernovae/list.csv','hidden_2018/list.csv','filed_as_stars/list.csv'):
    rr=list(csv.DictReader(open(B+f,encoding='utf8'))); k=rr[0].keys(); ra=[c for c in k if c.lower().startswith('ra')][0]; de=[c for c in k if c.lower().startswith('dec')][0]
    for r in rr:
        try: own.append((f.split('/')[0],list(r.values())[0],float(r[ra]),float(r[de])))
        except ValueError: print('bad',f,list(r.items())[:4]); break
TO=cKDTree(V(np.array([o[2] for o in own]),np.array([o[3] for o in own]))); so,io_=TO.query(X); so*=206265
c=collections.Counter(); left=[]
for x,S,I,so1,j in zip(L,s,i,so,io_):
    if x['oid'] in names: c['TNS name']+=1; x['tns']=1; continue
    if S<5: c['TNS place']+=1; continue
    if so1<3: c['ours '+own[j][0]]+=1; continue
    c['left']+=1; x['tns_near']=[round(float(S),1),R[I]['name']] if S<30 else None; left.append(x)
print(len(L),c); json.dump(left,open(P+'left.json','w'))
n=np.array([x['ndet'] for x in left]); du=np.array([x['lastmjd']-x['firstmjd'] for x in left]); p=np.array([x['probability'] for x in left])
print('ndet',np.percentile(n,[10,50,90]),'days',np.percentile(du,[10,50,90]),'stellar',sum(bool(x['stellar']) for x in left))
g=(du>15)&(du<400)&(n>=10); print('15-400 d, >=10 alerts:',g.sum(),' of which not on a star-like source:',sum(1 for x,q in zip(left,g) if q and not x['stellar']))
