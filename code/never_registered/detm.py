# alert history of each candidate (ALeRCE), 2 at a time -> d/<oid>.json
import json,urllib.request,time,os
from concurrent.futures import ThreadPoolExecutor
P='F:/Clusters/nova/unrep/'; os.makedirs(P+'dl',exist_ok=True)
L=sorted((x for x in json.load(open(P+'left.json')) if x['lastmjd']-x['firstmjd']>=400 and 10<=x['ndet']<80 and not x.get('stray')),key=lambda x:x['ndet'])
def f(x):
    F=P+'dl/'+x['oid']+'.json'
    if os.path.exists(F): return
    for k in range(3):
        try:
            D=json.loads(urllib.request.urlopen(urllib.request.Request('https://api.alerce.online/ztf/v1/objects/'+x['oid']+'/lightcurve',headers={'User-Agent':'research script'}),timeout=60).read())
            K=('mjd','fid','magpsf','sigmapsf','magap','isdiffpos','rb','drb','ra','dec','distnr','magnr','sgscore1','distpsnr1','sgmag1','srmag1','rfid','field','corrected','dubious','magpsf_corr'); json.dump(dict(det=[{q:z.get(q) for q in K if q in z} for z in D['detections']],non=[(z['mjd'],z['fid'],z['diffmaglim']) for z in D.get('non_detections',[])]),open(F,'w')); return
        except Exception as e: er=e; time.sleep(4)
    print('FAIL',x['oid'],repr(er)[:80],flush=True)
t=time.time()
with ThreadPoolExecutor(2) as E:
    for n,_ in enumerate(E.map(f,L)):
        if n%100==99: print(n+1,round(time.time()-t),'s',flush=True)
print('END',flush=True)
