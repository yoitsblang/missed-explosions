import sys,csv,time; sys.path.insert(0,'DATA/misfit'); from sq import q; from load import *
import json
L=[t for t in T if fl(t['beta-max'])]; O={}
for a in range(0,len(L),20):
    P=L[a:a+20]; w=' OR '.join('(ra BETWEEN %.6f AND %.6f AND dec BETWEEN %.6f AND %.6f)'%(float(t['_RA'])-.0006/max(.05,__import__('math').cos(__import__('math').radians(float(t['_DE'])))),float(t['_RA'])+.0006/max(.05,__import__('math').cos(__import__('math').radians(float(t['_DE'])))),float(t['_DE'])-.0006,float(t['_DE'])+.0006) for t in P)
    for k in range(4):
        try: r=q(f"SELECT ra,dec,sdss_phase,instrument,plate_or_fps_field f,mjd,programname,sdss_id,sas_url FROM allspec WHERE instrument='BOSS' AND sdss_phase=5 AND ({w})",180); break
        except Exception as e: r=''; print(a,repr(e)[:80]); time.sleep(8)
    for x in csv.DictReader(l for l in r.splitlines() if l and l[0]!='#'):
        t=min(P,key=lambda t:abs(float(t['_RA'])-float(x['ra']))+abs(float(t['_DE'])-float(x['dec']))); O.setdefault(t['ID'],[]).append(x)
    print(a,len(O),flush=True)
json.dump(O,open('sv5.json','w')); print({k:[(x['mjd'],x['programname']) for x in v][:3] for k,v in O.items()})
