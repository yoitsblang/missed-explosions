# every spectrum the NOIRLab archive holds at the place of each jet; one connection
import sys,json,time,math; sys.path.insert(0,'DATA/infall'); from spg import post; from load import *
O={}; L=sorted([t for t in T if fl(t['beta-max'])],key=lambda t:-fl(t['beta-max']))
for t in L:
    r,d=float(t['_RA']),float(t['_DE']); 
    if d<-30: continue
    e=1.2/3600; c=e/math.cos(math.radians(d))
    try: O[t['ID']]=post('find',dict(limit=30),dict(outfields=['sparcl_id','data_release','specid','redshift','redshift_warning','spectype','specprimary','ra','dec'],search=[['ra',r-c,r+c],['dec',d-e,d+e]]))[1:]
    except Exception as x: print(t['ID'],repr(x)[:80],flush=True)
    time.sleep(.6)
json.dump(O,open('sparcl.json','w')); print(len(O),sum(bool(v) for v in O.values()))
