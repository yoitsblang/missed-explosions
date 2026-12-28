# peak date, speed and colour of my supernovae from the public Pantheon+ table (Brout 2022, Scolnic 2022). No direction is printed.
import json,numpy as np
from prep import table,better
S=better(table()); H=None; R=[]
for l in open('ext/pantheon.dat'):
    w=l.split()
    if H is None: H=w; continue
    R.append(dict(zip(H,w)))
ra=np.array([float(r['RA']) for r in R]); de=np.array([float(r['DEC']) for r in R]); O={}
for i,s in S.items():
    d=np.hypot((ra-s['ra'])*np.cos(np.radians(s['dec'])),de-s['dec'])*3600; k=np.where(d<3)[0]
    if not len(k): continue
    q=[R[j] for j in k]; f=lambda n:np.array([float(x[n]) for x in q])
    w=1/f('PKMJDERR').clip(.05)**2; O[i]=dict(n=len(k),name=q[0]['CID'],sur=[x['IDSURVEY'] for x in q],t0=float((f('PKMJD')*w).sum()/w.sum()),t0e=float(max(.3,f('PKMJDERR').min())),x1=float(f('x1').mean()),x1e=float(np.hypot(f('x1ERR').min(),np.ptp(f('x1'))/2)),c=float(f('c').mean()),ce=float(np.hypot(f('cERR').min(),np.ptp(f('c'))/2)),mB=float(f('mB').mean()),zcmb=float(f('zCMB').mean()),ds=float(d[k].min()))
json.dump(O,open('pan.json','w')); import os
z=lambda i:os.path.exists(f'ztf/{i}.json') and len(json.load(open(f'ztf/{i}.json')))>=5
print(len(O),'matched; with useful redshift',sum(.012<S[i]['z']<.12 for i in O),'; already dated by ZTF',sum(z(i) for i in O)); print('date minus discovery, median and spread',np.median([O[i]['t0']-S[i]['date'] for i in O]),np.std([O[i]['t0']-S[i]['date'] for i in O]))
import collections; print(collections.Counter(tuple(sorted(set(v['sur']))) for v in O.values()))
