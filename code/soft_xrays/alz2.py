# every very soft DR2 source north of -29: ZTF alerts within 6" (ALeRCE)  -> alz2.json {name:[[oid,ndet,first,last,sep,g-r,stellar]]}
import json,urllib.request,os,time,math; from concurrent.futures import ThreadPoolExecutor as TP
F='alz2.json'; O=json.load(open(F)) if os.path.exists(F) else {}; S=[r for r in json.load(open('xsoft.json')) if r['dec']>-29.5]; print(len(S),flush=True); fail=[0]
def one(r):
    if r['n'] in O: return
    for k in range(4):
        try:
            j=json.load(urllib.request.urlopen(urllib.request.Request(f"https://api.alerce.online/ztf/v1/objects/?ra={r['ra']}&dec={r['dec']}&radius=7&page_size=20",headers={'User-Agent':'research script'}),timeout=60)); I=j['items']; break
        except Exception as e: time.sleep(2+3*k)
    else: fail[0]+=1; return
    O[r['n']]=[[i['oid'],i['ndet'],i['firstmjd'],i['lastmjd'],round(3600*math.hypot((i['meanra']-r['ra'])*math.cos(math.radians(r['dec'])),i['meandec']-r['dec']),2),i.get('g_r_mean'),i.get('stellar'),i['meanra'],i['meandec']] for i in I]
with TP(3) as p:
    for k,_ in enumerate(p.map(one,S)):
        if k%200==199: json.dump(dict(O),open(F+'.t','w')); os.replace(F+'.t',F); print(k+1,len(O),'fail',fail[0],'with alerts',sum(bool(v) for v in O.values()),flush=True)
json.dump(dict(O),open(F,'w')); print('END',len(O),fail[0],sum(bool(v) for v in O.values()))
