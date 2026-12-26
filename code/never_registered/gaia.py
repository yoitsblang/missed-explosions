# every candidate against Gaia DR4 (July 2014 - January 2020): sources within 1.5" -> gaia.json {oid:[[source_id,sep,G,n_obs,transits,class]]}
import sys,csv,io,json,os; sys.path+=['F:/Clusters/nova/holes']; from aup import aup as up
P='F:/Clusters/nova/unrep/'; F=P+'gaia.json'; O=json.load(open(F)) if os.path.exists(F) else {}; R=json.load(open(P+'shape.json')); L=[(o,R[o]['ra'],R[o]['dec']) for o in json.load(open(P+'good.json')) if o not in O]; print('ask',len(L))
if L:
    x=up("select t.qid,g.source_id,distance(t.r0,t.d0,g.ra,g.dec)*3600 as s,g.phot_g_mean_mag as m,g.phot_g_n_obs as nobs,g.astrometric_matched_transits as mt,g.phot_variable_best_class as cl from tap_upload.pn t join gaiadr4.gaia_source g on distance(t.r0,t.d0,g.ra,g.dec)<0.000417",L)
    if x[:3]=='ERR': print(x[:600]); sys.exit()
    for l in L: O[l[0]]=[]
    for r in csv.DictReader(io.StringIO(x)): O[r['qid'].strip()].append([r['source_id'],round(float(r['s']),2),r['m'] and round(float(r['m']),2),int(r['nobs'] or 0),int(r['mt'] or 0),r['cl']])
    json.dump(O,open(F,'w'))
S=[(o,v) for o,V in O.items() for v in V if v[1]<.4 and v[3]<170]; print(len(O),'with a source',sum(map(bool,O.values())),'short-lived at the place',len(S)); print(S[:20])
