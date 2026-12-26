# second harvest, for the time when ALeRCE's old light-curve classifier did not run (autumn 2023 - spring 2025): newer classifier + first-picture classifier -> obj3/<cl>_<mjd>.json
import json,urllib.request,time,sys,os
P='F:/Clusters/nova/unrep/'; B='https://api.alerce.online/ztf/v1/objects/?'; C=[('bhrf','lc_classifier_BHRF_forced_phot_top','Transient'),('stamp','stamp_classifier','SN')]
def g(u):
    for k in range(4):
        try: return json.loads(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research script'}),timeout=170).read())
        except Exception as e: er=e; time.sleep(8)
    print('FAIL',repr(er)[:100],flush=True)
a,b,st=map(int,sys.argv[1:4]); t0=time.time()
for m in range(a,b,st):
    for n,c,k in C:
        f=P+f'obj3/{n}_{m}_{st}.json'
        if os.path.exists(f): continue
        L=[]; p=1; bad=0
        while 1:
            r=g(B+f'classifier={c}&class={k}&ranking=1&firstmjd={m}&firstmjd={m+st}&ndet=10&ndet=5000&page_size=500&page={p}&count=false')
            if r is None: bad=1; break
            L+=r['items']
            if len(r['items'])<500: break
            p+=1
        if bad: continue
        json.dump([{q:x[q] for q in('oid','ndet','firstmjd','lastmjd','meanra','meandec','probability','g_r_max','stellar')} for x in L],open(f,'w')); print(n,m,len(L),round(time.time()-t0),'s',flush=True); time.sleep(1)
print('END',flush=True)
