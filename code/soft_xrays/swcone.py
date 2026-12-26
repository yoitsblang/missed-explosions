# every pointed X-ray observation that covered one of the 65 galaxies (cone around each place; a box in SQL, exact distance here)
import csv,json,numpy as np
from concurrent.futures import ThreadPoolExecutor
from swchk import q
from swall_tab import tab
G=[(g['xray_source'],float(g['galaxy_ra_deg']),float(g['galaxy_dec_deg'])) for g in csv.DictReader(open('out/list.csv',encoding='utf8'))]
C={'swiftmastr':('name,obsid,ra,dec,start_time,xrt_exposure AS expo',12),'xmmmaster':('name,obsid,ra,dec,time AS start_time,duration AS expo,pi_lname',15),'nicermastr':('name,obsid,ra,dec,time AS start_time,exposure AS expo',2),'chanmaster':('name,obsid,ra,dec,time AS start_time,exposure AS expo,status,pi',10),'numaster':('name,obsid,ra,dec,time AS start_time,exposure_a AS expo',6)}
def one(a):
    s,ra,de=a; R={}
    for t,(c,r) in C.items():
        w=r/60/np.cos(np.radians(de)); b=q(f"SELECT {c} FROM {t} WHERE ra BETWEEN {ra-w} AND {ra+w} AND dec BETWEEN {de-r/60} AND {de+r/60}")
        if b.startswith('ERR'): R[t]=b[:80]; continue
        L=tab(b) if '|' in b else []
        R[t]=[dict(x,sep=round(60*float(np.hypot((float(x['ra'])-ra)*np.cos(np.radians(de)),float(x['dec'])-de)),2)) for x in L]; R[t]=[x for x in R[t] if x['sep']<r]
    return s,R
O={}
with ThreadPoolExecutor(2) as ex:
    for s,R in ex.map(one,[('CTRL AT2019avd',125.9032,4.3829)]+G):
        O[s]=R
        for t,L in R.items():
            if isinstance(L,str): print(s,t,L)
            else:
                if L: print(s,t,len(L),'; '.join(sorted({f"{x['name']} {x['sep']}' {x['start_time'][:9]} {x['expo']} {x.get('status','')} {x.get('pi',x.get('pi_lname',''))}" for x in L})[:6]),flush=True)
json.dump(O,open('swcone.json','w'))
print('places',len(O))
