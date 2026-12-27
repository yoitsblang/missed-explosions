# second look at the slower stars (Gemini G14 + own winding): three classes; rewrites list.csv
import csv,numpy as np,glob,datetime as D
f=lambda v:float(v) if v not in('',None) else np.nan
r=[x for x in csv.DictReader(open('../gemini/G14_result.csv',encoding='utf8')) if x['section'].startswith('b')];need={x['gaia_dr3_id'] for x in r};S={}
for p in glob.glob('../fast/*.csv'):
    for q in csv.DictReader(open(p,encoding='utf8')):
        if q.get('source_id') in need: S[q['source_id']]=q
V={}
for x in r:
    q=S[x['gaia_dr3_id']];d=D.datetime.fromisoformat(x['obs_date_or_epoch'][:19]);y=(d-D.datetime(2016,1,1,12)).total_seconds()/86400/365.25;ra,de,pa,pd=[float(q[k]) for k in('ra','dec','pmra','pmdec')];c=np.cos(np.radians(de));X=(float(x['ra_deg'])-ra)*c*3600;Y=(float(x['dec_deg'])-de)*3600;s=np.hypot(X-pa/1000*y,Y-pd/1000*y);m=f(x['dmag'])
    if x['verdict']=='real flare': v='probably a real flare'
    elif m<-1: v='not decided'
    elif s<.7 and abs(m)<=1: v='the star itself'
    else: v='leftover of a star that moved'
    V[x['entry_name']]=(v,x,s,q)
if __name__=='__main__':
    import collections;print(collections.Counter(v[0] for v in V.values()));print(np.median([v[2] for v in V.values() if v[0].startswith('left')]),[ (k,round(v[2],2),v[1]['dmag']) for k,v in V.items() if v[0]=='not decided'])
    P='../../';L=list(csv.DictReader(open(P,encoding='utf8')));H=list(L[0]);have={x['register_name'] for x in L};print(collections.Counter(x['verdict'] for x in L))
    for x in L:
        if x['register_name'] in V and not x['verdict'].startswith('the star') : x['verdict']=V[x['register_name']][0]
    for k,(v,x,s,q) in V.items():
        if k not in have: L.append(dict(zip(H,(k,'' if x['entry_class_or_type']=='untyped' else x['entry_class_or_type'],x['obs_date_or_epoch'][:10],x['ra_deg'],x['dec_deg'],x['filter'],x['entry_mag'],'',x['gaia_dr3_id'],x['star_name'],round(float(x['pm_arcsec_yr']),3),x['quiescent_band_mag'],round(float(x['G_mag']),1),x['dist_ly'],round(s,2),v))))
    w=csv.DictWriter(open(P,'w',newline='',encoding='utf8'),H);w.writeheader();w.writerows(L);print(len(L),collections.Counter(x['verdict'] for x in L))
