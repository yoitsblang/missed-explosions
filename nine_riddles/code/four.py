import subprocess,sys,os,time
J=[('J0304-6020',46.1515,-60.3482),('J2343-4519',355.8729,-45.3279),('J2331-0836',352.8658,-8.6121),('J2149+1827',327.3104,18.4642),('J2309-1512',347.4918,-15.2019),('J2344-1121',356.0001,-11.3665),('J1728+0916',262.2476,9.2697),('J2321-1521',350.3087,-15.3584),('J2234-6757',338.6292,-67.9561),('J2316-1941',349.1658,-19.6871)]
os.chdir('TOOLS/lens'); t0=time.time()
for n,a,d in J:
    if os.path.exists(f'spx/br_{n}.json'): continue
    p=subprocess.run([sys.executable,'-X','utf8','spxb.py','br_'+n,str(a),str(d)],capture_output=True,text=True,creationflags=0x40|0x08000000); print(n,round(time.time()-t0),[l for l in p.stdout.splitlines() if l.startswith('good')] or p.stderr[-300:],flush=True)
