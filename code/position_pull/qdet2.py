import json,urllib.request,time,os
from concurrent.futures import ThreadPoolExecutor as TP
F='qdet.json'; R=json.load(open(F)) if os.path.exists(F) else {}
def get(o):
    for k in range(3):
        try: return o,[(round(x['mjd'],3),x['fid'],int(str(x['pid'])[9:11]) if len(str(x['pid']))==13 else int(str(x['pid'])[-4:-2]) if x['pid'] else None,x['ra'],x['dec'],round(x['magpsf'],2),1 if x['isdiffpos'] in(1,'1','t') else -1,round(x.get('rb') or 0,2),round(x['distnr'],3) if x.get('distnr') is not None else None) for x in json.load(urllib.request.urlopen(urllib.request.Request(f'https://api.alerce.online/ztf/v1/objects/{o}/lightcurve',headers={'User-Agent':'research script'}),timeout=60))['detections']]
        except Exception as e: time.sleep(3)
    return o,None
t=time.time()
while time.time()-t<2400:
    L=json.load(open('qso_list.json')); T=sorted([o for o in L if o not in R and (L[o][0]>285 or L[o][0]<80)],key=lambda o:o[::-1])[:60]
    if not T:
        if 'END' in open('qso.log').read(): break
        time.sleep(15); continue
    with TP(2) as p:
        for o,d in p.map(get,T): R[o]=d
    json.dump(R,open(F,'w')); print(len(R),round(time.time()-t),flush=True)
print('END',len(R))
