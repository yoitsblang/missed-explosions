# when did Gaia look at this place? epochs of bright neighbours -> gnb.py ra dec
import sys,urllib.request,urllib.parse,csv,io; sys.path.insert(0,'F:/Clusters/nova/holes'); import gep
a,d=float(sys.argv[1]),float(sys.argv[2]); from aup import aup
s=aup("select g.source_id,g.ra,g.dec,g.phot_g_mean_mag as g,g.phot_g_n_obs as n,distance(t.r0,t.d0,g.ra,g.dec)*3600 as s from tap_upload.pn t join gaiadr4.gaia_source g on distance(t.r0,t.d0,g.ra,g.dec)<0.02 where g.phot_g_mean_mag<18.5",[('x',a,d)]); print(s[:900])
for r in sorted(csv.DictReader(io.StringIO(s)),key=lambda r:float(r['s']))[:2]:
    print(gep.get(r['source_id'])); T=[]
    for x in csv.DictReader(open(gep.P+f"gep/{r['source_id']}.csv")):
        try: T.append(round((float(x['g_obs_time'])+55197-58119)/365.25+2018,3))
        except ValueError: pass
    print(r['source_id'],r['g'],sorted(set(T)))
