# alerts of missing light (ALeRCE) for the one-orbit candidates and the new repeating stars
import json,sys,os,time,numpy as np
sys.path.insert(0,'g38')
import urllib.request
from geo import *
def get(u,n=4):
    for k in range(n):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research script'}),timeout=60).read().decode('utf8','replace')
        except Exception as e: er=e;time.sleep(4*(k+1))
    return 'ERR '+str(er)
z=np.load('orb.npz');ix={int(i):n for n,i in enumerate(z['id'])};F=json.load(open('e4/fin_all.json'));old={s['id'] for s in json.load(open('fin.json'))}
L=[s['id'] for s in F if s['id'] not in old]+json.load(open('e4/one.json'));O=json.load(open('e4/al.json')) if os.path.exists('e4/al.json') else {}
for n,i in enumerate(L):
    if str(i) in O: continue
    ra,de=z['ra'][ix[i]],z['dec'][ix[i]];t=get(f'https://api.alerce.online/ztf/v1/objects?ra={ra:.6f}&dec={de:.6f}&radius=2.5&page_size=20')
    if t.startswith('ERR'): print(i,t[:80],flush=True);continue
    A=[]
    for x in json.loads(t)['items']:
        q=get(f"https://api.alerce.online/ztf/v1/objects/{x['oid']}/lightcurve")
        if q.startswith('ERR'): print(i,q[:80],flush=True);break
        A+=[(x['oid'],a['mjd'],a['fid'],a['magpsf'],a['sigmapsf'],a['isdiffpos'],a.get('magpsf_corr'),a.get('distnr'),a.get('has_stamp')) for a in json.loads(q)['detections']]
    else: O[str(i)]=A
    if n%25==0: json.dump(O,open('e4/al.json','w'));print(n,len(L),flush=True)
    time.sleep(.3)
json.dump(O,open('e4/al.json','w'));print('END',len(O))
