# more nights from Sloan-V (DR20) for the chosen quasars: list first
import sys,json,time,numpy as np; sys.path.insert(0,'TOOLS'); from sq import q
Z=np.load('list.npz'); D=Z['D']; I=json.load(open('l3.json')); out=[]; t0=time.time()
for j in range(0,len(I),14):
    w=' or '.join(f"(racat between {D['TARGET_RA'][i]-.0006:.5f} and {D['TARGET_RA'][i]+.0006:.5f} and deccat between {D['TARGET_DEC'][i]-.0005:.5f} and {D['TARGET_DEC'][i]+.0005:.5f})" for i in I[j:j+14])
    for tr in range(3):
        try: r=q(f"select field,mjd,catalogid,z,sn_median_all,racat,deccat,run2d,class from spAll_epoch where {w}",90); break
        except Exception as e: r=''; time.sleep(4)
    for l in r.splitlines()[2:]:
        x=l.split(',')
        if len(x)<9: continue
        ra,de=float(x[5]),float(x[6]); k=min(I,key=lambda i:np.hypot((D['TARGET_RA'][i]-ra)*np.cos(np.radians(de)),D['TARGET_DEC'][i]-de)); out.append((k,*x))
    print(j,len(out),round(time.time()-t0),flush=True)
json.dump(out,open('v3.json','w')); print('done',len(out),len({o[0] for o in out}))
