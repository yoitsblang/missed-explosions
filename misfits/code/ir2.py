import json,subprocess,os,sys,time
A=json.load(open('rows.json')); B=json.load(open('rows2.json')); K=json.load(open('key.json')); I=json.load(open('info.json'))
first=[131,369,629,474,341,584,305,642,350,396,463,417,437,323,374,152,222,225,256,273,8,20,368,379,455,469,445,421,408,334,290,61,354,363,385,431,57,219,94,36,82,156,229,127,777,756,701,516]
R=[r for r in A+B if r['n'] in first or (r['z'] and r['s'] in 'sp' and not r['desi_ok'] and not r['right'])]
R.sort(key=lambda r:(first.index(r['n']) if r['n'] in first else 99,r['s']!='s',r['G']))
os.chdir('DATA/lens'); t0=time.time()
for r in R:
    f='mf_'+r['t']
    if os.path.exists(f'spx/{f}.json'): continue
    if os.path.exists('DATA/misfit/STOP_IR'): break
    try: p=subprocess.run([sys.executable,'-X','utf8','spx.py',f,str(r['ra']),str(r['dec'])],capture_output=True,text=True,timeout=400,creationflags=0x40|0x08000000); print(r['n'],round(time.time()-t0),[l for l in p.stdout.splitlines() if l.startswith('good')] or p.stderr[-200:],flush=True)
    except subprocess.TimeoutExpired: print(r['n'],'timeout',flush=True)
