# every public ZTF exposure (one row per pointing: ccd 6 quadrant 1): time, filter, field, depth -> exp/<jd0>.csv ; gives observed nights without any need of alerts
import urllib.request,os,time
t0=time.time(); S=50; J=list(range(2458190,2461360,S)); J.sort(key=lambda j:-j)
for j in J:
    p=f'exp/{j}.csv'
    if os.path.exists(p): continue
    u=f'https://irsa.ipac.caltech.edu/ibe/search/ztf/products/sci?ct=csv&COLUMNS=obsjd,fid,field,maglimit,ipac_gid&WHERE=ccdid=6+AND+qid=1+AND+obsjd%3E={j}+AND+obsjd%3C{j+S}'
    for k in range(6):
        try:
            d=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research script'}),timeout=280).read().decode()
            if not d.startswith('obsjd'): raise ValueError(d[:200])
            open(p,'w').write(d); print(j,d.count('\n'),round(time.time()-t0),flush=True); break
        except Exception as e: print(j,'R',str(e)[:150],flush=True); time.sleep(20)
print('END')
