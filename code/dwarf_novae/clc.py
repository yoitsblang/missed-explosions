# light curves of the CV-like objects that are not in VSX/Milliquas/TNS -> clc.json (runs beside vsx.py)
import json,urllib.request,time,os
from concurrent.futures import ThreadPoolExecutor as TP
O=json.load(open('cvlist.json')); F='clc.json'; R=json.load(open(F)) if os.path.exists(F) else {}; t=time.time(); Q=('mjd','fid','magpsf','sigmapsf','isdiffpos','rb','drb','ra','dec','distnr','magpsf_corr','rfid')
def g(o):
    for k in range(3):
        try: D=json.load(urllib.request.urlopen(urllib.request.Request(f'https://api.alerce.online/ztf/v1/objects/{o}/lightcurve',headers={'User-Agent':'research script'}),timeout=60)); return o,dict(det=[[z.get(q) for q in Q] for z in D['detections']],non=[(round(z['mjd'],2),z['fid'],round(z['diffmaglim'],2)) for z in D.get('non_detections',[]) if z['diffmaglim']])
        except Exception as e: time.sleep(3)
    return o,None
while time.time()-t<7000:
    try: V=json.load(open('vsx.json'))
    except Exception: time.sleep(2); continue
    T=[o for o in V if o not in R and not any(x[1]<3.5 for x in V[o])][:40]
    if not T:
        if 'END' in open('vsx.log').read(): break
        time.sleep(20); continue
    with TP(2) as p:
        for o,d in p.map(g,T): R[o]=d
    json.dump(R,open(F+'.t','w')); os.replace(F+'.t',F); print(len(R),round(time.time()-t),flush=True)
print('END',len(R))
