# pool against Gaia DR4 within 0.8" -> sr/gx.json {id:[[source_id,sep,G,nobs,class]]}
import sys,json,csv,io,time,os; sys.path.append('F:/Clusters/nova/holes'); from aup import aup
P='F:/Clusters/nova/holes/sr/'; F=P+'gx.json'; O=json.load(open(F)) if os.path.exists(F) else {}; L=[(o['id'],o['ra'],o['dec']) for o in json.load(open(P+'pool.json')) if o['id'] not in O]; t0=time.time(); print('to ask',len(L),flush=True); N=4000
for k in range(0,len(L),N):
    if time.time()-t0>float(sys.argv[1]): print('time up'); break
    R=L[k:k+N]; x=aup("select t.qid,g.source_id,distance(t.r0,t.d0,g.ra,g.dec)*3600 as s,g.phot_g_mean_mag as m,g.phot_g_n_obs as nobs,g.phot_variable_best_class as cl from tap_upload.pn t join gaiadr4.gaia_source g on distance(t.r0,t.d0,g.ra,g.dec)<0.000223",R)
    if x[:3]=='ERR': print(k,x[:300],flush=True); time.sleep(60); continue
    for r in R: O[r[0]]=[]
    for r in csv.DictReader(io.StringIO(x)): O[r['qid'].strip()].append([r['source_id'],round(float(r['s']),2),r['m'] and round(float(r['m']),2),int(r['nobs'] or 0),r['cl']])
    json.dump(O,open(F+'.t','w')); os.replace(F+'.t',F); print(k+len(R),'without source',sum(not v for v in O.values()),round(time.time()-t0),'s',flush=True)
print('END')
