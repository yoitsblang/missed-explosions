# issue 1b. windows start 28 December 2026 00:00 UT. python freeze_b.py [T outfile]   (another T = test on the past)
import sys,zlib
from core import *
import clean,cal,final
T=int(sys.argv[1]) if len(sys.argv)>1 else 61402;OUT=sys.argv[2] if len(sys.argv)>2 else 'forecast_2026-12-27b.csv';M={int(k):[np.array(v[0]),np.array(v[1]),v[2]] for k,v in json.load(open('model.json')).items()};SH={int(k):v for k,v in json.load(open('shift.json')).items()} if T==61402 else {14:(0,0),30:(0,0)}
BAD=clean.bad();R,X=stars();day=lambda m:str(np.datetime64('1858-11-17')+np.timedelta64(int(m),'D'));rows=[];drop=dict(bad=0,view=0,fit=0,season=0)
for r in R:
    if r.o in BAD: drop['bad']+=1;continue
    v=r.view(T)
    if v is None: drop['view']+=1;continue
    f=fit(v,T)
    if f is None: drop['fit']+=1;continue
    dp=v['deep'][v['deep']<T-LAG];sh={w:float(np.mean([decided(dp,T-round(365.25*k)+e,T-round(365.25*k)+e+w,MINOB[w]) for k in range(1,6) for e in(-14,-7,0,7,14)])) for w in(14,30)}
    if sh[30]==0: drop['season']+=1;continue
    rng=np.random.default_rng(zlib.crc32(r.o.encode()));P,_=sim(f,T,(14,30),20000,rng);q={}
    for j,w in enumerate((14,30)):
        a=feats(T,v,f,P,w,j);x=cal.feat(a[1],a[0],a[2],a[3],a[4],a[5],a[6]);p,o=cal.apply(M[w],x,np.array([[1,cal.L(np.array(a[0]))]]));q[w]=tuple(float(final.shifted(v,b)[0]) for v,b in zip((p,o),SH[w]))
    q[30]=(max(q[30][0],q[14][0]),q[30][1])
    g=r.g;rows.append(dict(ztf=r.o,other_numbers=' '.join(x for x in r.oids if x!=r.o),name=g['name'],type=g['ty'],ra=round(g['ra'],5),dec=round(g['de'],5),window_start_mjd=T,limit_mag=round(v['thr'],3),ztf_fields=' '.join(map(str,v['fs'])),last_outburst_seen=day(v['E'][-1][0]),usual_gap_days=round(exp(f['mu']),1),spread=round(f['s'],2),gaps_used=f['nc'],p_14d=round(q[14][0],3),p_30d=round(q[30][0],3),rate_only_14d=round(q[14][1],3),rate_only_30d=round(q[30][1],3),chance_watched_14d=round(sh[14],2),chance_watched_30d=round(sh[30],2)))
rows.sort(key=lambda r:r['ra']);w=csv.DictWriter(open(OUT,'w',newline='',encoding='utf8'),list(rows[0]));w.writeheader();w.writerows(rows)
A=lambda k:np.array([r[k] for r in rows],float);print(OUT,len(rows),drop,'expected 14 d %.0f, 30 d %.0f; rate only %.0f %.0f | watched %.0f %.0f, expected among them %.0f %.0f'%(A('p_14d').sum(),A('p_30d').sum(),A('rate_only_14d').sum(),A('rate_only_30d').sum(),A('chance_watched_14d').sum(),A('chance_watched_30d').sum(),(A('p_14d')*A('chance_watched_14d')).sum(),(A('p_30d')*A('chance_watched_30d')).sum()));print(np.histogram(A('p_14d'),np.arange(0,1.01,.1))[0],np.histogram(A('p_30d'),np.arange(0,1.01,.1))[0],'candidates',sum(r['type'].startswith('cand') for r in rows),'with other numbers',sum(bool(r['other_numbers']) for r in rows))
