# ALeRCE light curves of known dwarf novae (+ our new ones) -> lc/<oid>.json, compact
import json,urllib.request,time,os
from concurrent.futures import ThreadPoolExecutor as TP
os.makedirs('lc',exist_ok=True); S=[s[0] for s in json.load(open('sel.json'))]; N=[x['o'] for x in json.load(open('../cv/cv2.json'))]; t=time.time()
def g(o):
    p=f'lc/{o}.json'
    if os.path.exists(p): return 0
    for k in range(4):
        try:
            D=json.load(urllib.request.urlopen(urllib.request.Request(f'https://api.alerce.online/ztf/v1/objects/{o}/lightcurve',headers={'User-Agent':'research script'}),timeout=60))
            if not D.get('detections'): time.sleep(2); continue
            json.dump(dict(det=[[round(z['mjd'],4),z['fid'],round(z['magpsf'],3),z['isdiffpos'],round(z['magpsf_corr'],3) if z.get('magpsf_corr') and z['magpsf_corr']<30 else None,round(z['sigmapsf'],3),z.get('distnr')] for z in D['detections']],non=[(round(z['mjd'],3),z['fid'],round(z['diffmaglim'],2)) for z in D.get('non_detections',[]) if z['diffmaglim']]),open(p,'w')); return 1
        except Exception as e: time.sleep(4)
    return -1
T=N+S; c={0:0,1:0,-1:0}
with TP(3) as p:
    for i,r in enumerate(p.map(g,T)):
        c[r]+=1
        if i%100==0: print(i,len(T),c,round(time.time()-t),flush=True)
print('END',c)
