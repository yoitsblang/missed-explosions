import csv,json,re,numpy as np
from swchk import q
from swall_tab import tab
R='../../'
P=[(r['ztf_object'],float(r['ra_deg']),float(r['dec_deg'])) for r in csv.DictReader(open(R+'torn_stars/candidates.csv',encoding='utf8'))]
def s(x):
    a,b=x.split(); sg=-1 if b[0] in '-−' else 1; h=[float(v) for v in a.split(':')]; d=[float(v) for v in b[1:].split(':')]; return 15*(h[0]+h[1]/60+h[2]/3600),sg*(d[0]+d[1]/60+d[2]/3600)
P+=[('flared_twice',*s('14:55:55.69 +24:36:22.4')),('gravity_lens',*s('19:07:40.42 +04:48:43.8')),('erupting_star',*s('18:05:12.26 -20:30:23.1')),('slow1',*s('00:29:56.59 +39:55:02.3')),('slow2',*s('02:53:59.91 +25:22:33.9')),('slow3',*s('23:53:01.56 -03:34:07.8')),('CTRL_AT2019qiz',71.65785,-10.22638)]
C={'swiftmastr':('name,obsid,ra,dec,start_time,xrt_exposure AS expo',12),'xmmmaster':('name,obsid,ra,dec,time AS start_time,duration AS expo,pi_lname',15),'nicermastr':('name,obsid,ra,dec,time AS start_time,exposure AS expo',2),'chanmaster':('name,obsid,ra,dec,time AS start_time,exposure AS expo,pi',10)}
O={}
for n,ra,de in P:
    O[n]={}
    for t,(c,r) in C.items():
        w=r/60/np.cos(np.radians(de)); b=q(f"SELECT {c} FROM {t} WHERE ra BETWEEN {ra-w} AND {ra+w} AND dec BETWEEN {de-r/60} AND {de+r/60}")
        if b.startswith('ERR'): print(n,t,'ERR',flush=True); continue
        L=[dict(x,sep=round(60*float(np.hypot((float(x['ra'])-ra)*np.cos(np.radians(de)),float(x['dec'])-de)),1)) for x in tab(b)]; L=[x for x in L if x['sep']<r]; O[n][t]=L
        if L: print(n,t,len(L),'; '.join(sorted({f"{x['name']} {x['sep']}' {x['start_time'][:9]} {x['expo'][:7]} {x['obsid']}" for x in L})[:8]),flush=True)
    print(n,'done',flush=True)
json.dump(O,open('swtorn.json','w'))
