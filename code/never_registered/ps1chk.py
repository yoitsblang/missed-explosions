# every remaining candidate: Pan-STARRS stack sources within 1.2" (point-like or extended?) -> ps1.json
import json,urllib.request,urllib.parse,csv,io,math,time,os; from concurrent.futures import ThreadPoolExecutor
P='F:/Clusters/nova/unrep/'; J=json.load(open(P+'judged.json')); F=P+'ps1.json'; O=json.load(open(F)) if os.path.exists(F) else {}
L=[(o,v) for o,v in J.items() if not v['why'] and v['dec']>-29.5 and o not in O]; print(len(L),flush=True)
C='raStack,decStack,gPSFMag,rPSFMag,iPSFMag,zPSFMag,gKronMag,rKronMag,iKronMag,zKronMag'
def f(a):
    o,v=a
    for k in range(3):
        try:
            s=urllib.request.urlopen(urllib.request.Request('https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/stack.csv?'+urllib.parse.urlencode(dict(ra=v['ra'],dec=v['dec'],radius=6/3600,columns='['+C+']')),headers={'User-Agent':'research script'}),timeout=60).read().decode()
            R=[]
            for r in csv.DictReader(io.StringIO(s)): R.append([round(math.hypot((float(r['raStack'])-v['ra'])*math.cos(math.radians(v['dec'])),float(r['decStack'])-v['dec'])*3600,2)]+[round(float(r[c]),2) for c in C.split(',')[2:]])
            O[o]=sorted(R); return
        except Exception as e: er=e; time.sleep(3)
    print(o,repr(er)[:80],flush=True)
t=time.time()
with ThreadPoolExecutor(3) as E:
    for n,_ in enumerate(E.map(f,L)):
        if n%50==49: json.dump(dict(O),open(F,"w")) if n%200==199 else None; print(n+1,round(time.time()-t),flush=True)
json.dump(O,open(F,'w')); print('END',len(O))
