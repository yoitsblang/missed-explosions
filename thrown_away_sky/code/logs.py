# the observers' night logs of all old Sloan nights, from the NERSC mirror -> log/<mjd>_man.txt
import json,os,sys,time,urllib.request,urllib.error; from concurrent.futures import ThreadPoolExecutor
B='https://portal.nersc.gov/cfs/cosmo/data/sdss/dr17/env/ASTROLOG_DIR'; M=sorted({int(x) for p in json.load(open('plates.json')) for x in p[2].split()}|{int(p[1]) for p in json.load(open('plates.json'))}); os.makedirs('log',exist_ok=True); st={}
def g(m):
    o=f'log/{m}_man.txt'
    if os.path.exists(o): return m,'have'
    for n in ('manualLog-full.txt','manualLog.txt','manualLog.par'):
        for tr in range(3):
            try: b=urllib.request.urlopen(urllib.request.Request(f'{B}/{m}/{n}',headers={'User-Agent':'research script'}),timeout=40).read(); open(o,'wb').write(b); return m,n
            except urllib.error.HTTPError as e:
                if e.code==404: break
                time.sleep(5*(tr+1))
            except Exception: time.sleep(5*(tr+1))
    return m,'none'
t0=time.time()
with ThreadPoolExecutor(2) as x:
    for i,(m,s) in enumerate(x.map(g,M)):
        st[m]=s
        if i%200==0: print(i,len(M),round(time.time()-t0),'s',flush=True); json.dump(st,open('logs.json','w'))
json.dump(st,open('logs.json','w')); print('done')
