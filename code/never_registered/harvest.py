# every ZTF alert object that ALeRCE's light-curve classifier calls a transient (first rank), by month of first alert -> obj/<mjd>.json
import json,urllib.request,time,sys,os
P='F:/Clusters/nova/unrep/'; os.makedirs(P+'obj',exist_ok=True); B='https://api.alerce.online/ztf/v1/objects/?'
def g(u):
    for k in range(3):
        try: return json.loads(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research script'}),timeout=150).read())
        except Exception as e: er=e; time.sleep(6)
    print('FAIL',repr(er)[:100],flush=True)
a,b,st=map(int,sys.argv[1:4]); t0=time.time()
for m in range(a,b,st):
    f=P+f'obj/{m}_{st}.json'
    if os.path.exists(f): continue
    L=[]; p=1; bad=0
    while 1:
        r=g(B+f'classifier=lc_classifier_top&class=Transient&ranking=1&firstmjd={m}&firstmjd={m+st}&ndet=7&ndet=5000&page_size=500&page={p}&count=false')
        if r is None: bad=1; break
        L+=r['items']
        if len(r['items'])<500: break
        p+=1
    if bad: continue
    json.dump([{k:x[k] for k in('oid','ndet','firstmjd','lastmjd','meanra','meandec','probability','g_r_max','stellar')} for x in L],open(f,'w')); print(m,len(L),round(time.time()-t0),'s',flush=True); time.sleep(1)
print('END',flush=True)
