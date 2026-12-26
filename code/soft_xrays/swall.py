import csv,json,re,numpy as np
from swchk import q
T={}
def tab(b):
    L=[l for l in b.split('\n') if '|' in l]; h=[x.strip() for x in L[0].split('|')]; return [dict(zip(h,[x.strip() for x in l.split('|')])) for l in L[1:]]
for t,c in (('swiftmastr','name,obsid,ra,dec,start_time,xrt_exposure AS expo'),('xmmmaster','name,obsid,ra,dec,time AS start_time,duration AS expo'),('nicermastr','name,obsid,ra,dec,time AS start_time,exposure AS expo'),('chanmaster','name,obsid,ra,dec,time AS start_time,exposure AS expo')):
    b=q(f"SELECT {c} FROM {t} WHERE name LIKE 'eRASS%' OR name LIKE 'ERASS%' OR name LIKE '%eRO%' OR name LIKE '%eROSITA%' OR name LIKE '%SRG%'")
    if b.startswith('ERR'): print(t,b[:200]); continue
    T[t]=tab(b); print(t,len(T[t]),len({x['name'] for x in T[t]}))
json.dump(T,open('ero_targets.json','w'))
G=list(csv.DictReader(open('out/list.csv',encoding='utf8'))); F=list(csv.DictReader(open('out/flashes.csv',encoding='utf8'))); print(list(F[0].keys())[:8])
P=[(g['xray_source'],float(g['galaxy_ra_deg']),float(g['galaxy_dec_deg'])) for g in G]
def nm(n):
    m=re.search(r'J(\d{2})(\d{2})(\d{2}(?:\.\d)?)\s*([+-])(\d{2})(\d{2})(\d{2})?',n)
    if not m: return None
    a=m.groups(); return 15*(int(a[0])+int(a[1])/60+float(a[2])/3600),(1 if a[3]=='+' else -1)*(int(a[4])+int(a[5])/60+int(a[6] or 0)/3600)
N=0
for t,L in T.items():
    for x in L:
        try: c=[(float(x['ra']),float(x['dec']))]
        except: c=[]
        k=nm(x['name']); c+= [k] if k else []; N+=bool(k)
        for s,ra,de in P:
            for w,(a,b) in zip(('pointing','name'),c):
                d=60*np.hypot((a-ra)*np.cos(np.radians(de)),b-de)
                if d<(12 if w=='pointing' else 1): print(s,'|',t,x['name'],x['obsid'],x['start_time'],x['expo'],w,'%.2f arcmin'%d)
print('names with coordinates',N)
