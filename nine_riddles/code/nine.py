import subprocess,sys,os,time
J=[('J0219+4828',34.9536,48.4683),('J0712+3142',108.2353,31.7060),('J1040+6711',160.1677,67.1917),('J1418+6702',214.6939,67.0424),('J2330+3937',352.6161,39.6210)]
while 'J2316-1941' not in open('four.log').read(): time.sleep(5)
os.chdir('TOOLS/lens'); t0=time.time()
for n,a,d in J:
    if os.path.exists(f'spx/br_{n}.json'): continue
    p=subprocess.run([sys.executable,'-X','utf8','spxb.py','br_'+n,str(a),str(d)],capture_output=True,text=True,creationflags=0x40|0x08000000); print(n,round(time.time()-t0),[l for l in p.stdout.splitlines() if l.startswith('good')] or p.stderr[-300:],flush=True)
