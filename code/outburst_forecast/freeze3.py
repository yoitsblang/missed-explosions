# the real forecast: windows start 28 December 2026 00:00 UT (MJD 61402). Model fc3.py + cal3.json
import json,csv,numpy as np
from math import exp
import fc3; from fc3 import *
import cal3 as cal
O='../../'
T=61402;K=json.load(open('cal3.json'));S={s[0]:s for s in json.load(open('sel.json'))};N={x['o']:x for x in json.load(open('../cv/cv2.json'))};L=cal.L;day=lambda m:str(np.datetime64('1858-11-17')+np.timedelta64(int(m),'D'))
bad={'ZTF18aapsloa','ZTF18acfdnqs','ZTF18aazlonz','ZTF18actblnz','ZTF18abasdhf','ZTF19aaqwqtj'};B0={}
for w in(14,30): i=cal.W==w;B0[w]=cal.logit(np.stack([np.ones(i.sum()),L(cal.p0[i])],1),cal.y[i])
pos=lambda o:(S[o][5],S[o][6]) if o in S else (N[o]['ra'],N[o]['dec']);rows=[];drop=dict(fit=0,season=0,double=0);P=[]
for o,r in sorted(R.items(),key=lambda z:-len(z[1]['al'])):
    if o in bad: continue
    ra,de=pos(o)
    if any(abs(de-b)<.0012 and abs((ra-a+180)%360-180)*np.cos(np.radians(de))<.0012 for a,b in P): drop['double']+=1;continue
    f=fit(r,T)
    if f is None: drop['fit']+=1;continue
    sh={w:np.mean([decided(r['nt'],T-round(365.25*k)+e,T-round(365.25*k)+e+w,MINOB[w]) for k in range(1,6) for e in(-14,-7,0,7,14)]) for w in(14,30)}
    if sh[14]==0 and sh[30]==0: drop['season']+=1;continue
    P.append((ra,de));rng=np.random.default_rng(int(o[3:5])*1000+len(rows));pp,_=sim(f,T,(14,30),20000,rng);age=T-f['ob'][-1];ph=(T-f['E'][-1][0])/exp(f['mu']);q={}
    for j,w in enumerate((14,30)):
        p0=1-exp(-f['rate']*w);p1=pp[j];x=np.array([1,L(p1),L(p0),L(p1)*f['s'],f['s'],f['mu']-3.5,(f['mu']-3.5)**2,min(ph,6),np.log1p(f['nc']),min(age,60)/30]);q[w]=(float(1/(1+np.exp(-x@np.array(K[str(w)])))),float(1/(1+np.exp(-(B0[w]@np.array([1,L(p0)]))))))
    q[14]=(min(q[14][0],.75),q[14][1]);q[30]=(min(max(q[30][0],q[14][0]),.95),q[30][1]);d=None
    if f['nc']>=6 and f['s']<=.24 and ph<1:
        g=dict(f);g['s']=f['s']*1.4;_,d=sim(g,T,(14,30),20000,rng)
    s=S.get(o);rows.append(dict(ztf=o,name=s[1] if s else '',type=s[2] if s else 'candidate (this project)',ra=round(ra,5),dec=round(de,5),window_start_mjd=T,limit_mag=round(r['thr'],3),ztf_fields=' '.join(map(str,r['fs'])),last_outburst_seen=day(f['E'][-1][0]),usual_gap_days=round(exp(f['mu']),1),spread=round(f['s'],2),gaps_used=f['nc'],p_14d=round(q[14][0],3),p_30d=round(q[30][0],3),rate_only_14d=round(q[14][1],3),rate_only_30d=round(q[30][1],3),next_best_date=day(d[1]) if d else '',next_from=day(d[0]) if d else '',next_to=day(d[2]) if d else '',next_from_mjd=round(d[0],2) if d else '',next_to_mjd=round(d[2],2) if d else '',chance_watched_14d=round(float(sh[14]),2),chance_watched_30d=round(float(sh[30]),2)))
rows.sort(key=lambda r:(r['ra']));w=csv.DictWriter(open(O+'forecast_2026-12-27.csv','w',newline='',encoding='utf8'),list(rows[0]));w.writeheader();w.writerows(rows)
p=np.array([r['p_14d'] for r in rows]);p3=np.array([r['p_30d'] for r in rows]);sh=np.array([r['chance_watched_14d'] for r in rows]);s3=np.array([r['chance_watched_30d'] for r in rows])
print(len(rows),drop,'expected 14d',p.sum().round(0),'30d',p3.sum().round(0),'| likely decided',sh.sum().round(0),s3.sum().round(0),'expected among them',(p*sh).sum().round(0),(p3*s3).sum().round(0));print(np.histogram(p,np.arange(0,1.01,.1))[0],np.histogram(p3,np.arange(0,1.01,.1))[0]);print('new',sum(r['type'].startswith('cand') for r in rows),'dated',sum(bool(r['next_best_date']) for r in rows))
for r in sorted([r for r in rows if r['next_best_date']],key=lambda r:r['spread']): print(r['ztf'],r['name'],r['type'],r['usual_gap_days'],r['spread'],r['gaps_used'],'last',r['last_outburst_seen'],'| next',r['next_from'],r['next_best_date'],r['next_to'],'p14',r['p_14d'],'mag',r['limit_mag'],'watched',r['chance_watched_14d'],r['chance_watched_30d'])
