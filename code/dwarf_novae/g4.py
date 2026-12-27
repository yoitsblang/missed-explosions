import sys,csv,io,json; sys.path.insert(0,'../holes'); from aup import aup as up
G=json.load(open('good.json')); S=json.load(open('score.json')); L=[(x['o'],x['ra'],x['dec']) for x in S]
O={}
for k in range(0,len(L),800):
    x=up("select t.qid,g.source_id,distance(t.r0,t.d0,g.ra,g.dec)*3600 as s,g.phot_g_mean_mag as m,g.phot_bp_mean_mag as b,g.phot_rp_mean_mag as r,g.parallax as plx,g.parallax_error as pe,g.pm as pm,g.phot_variable_best_class as cl from tap_upload.pn t join gaiadr4.gaia_source g on distance(t.r0,t.d0,g.ra,g.dec)<0.0006",L[k:k+800])
    if x[:3]=='ERR': print(x[:800]); break
    for r in csv.DictReader(io.StringIO(x)): O.setdefault(r['qid'].strip(),[]).append({a:r[a] for a in r if a!='qid'})
json.dump(O,open('g4.json','w')); print(len(L),len(O)); import collections
f=lambda o:sorted(O.get(o,[]),key=lambda r:float(r['s']))
print(collections.Counter((f(x['o'])[0]['cl'] if f(x['o']) else 'no source') for x in G)); print(collections.Counter((f(x['o'])[0]['cl'] if f(x['o']) else 'no source') for x in S))
for x in G:
    r=f(x['o']); r=r[0] if r else None; print(x['o'],x['nob'],x['pk'],x['amp'],x['gr'],r and {k:(v[:7] if k!='source_id' else v) for k,v in r.items()})
