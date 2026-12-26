# published dust-glow flares (Flaires, Necker and others 2025) against the light tables of ZTF: was there a flash of light? same tests as xknown.py -> irhunt.json
import json,os,sys,numpy as np
from snad import cone; from xhunt import groups,table,hits; from xknown import fine,fh
F=[l.rstrip('\n').split('\t') for l in open('../lit/vz/flaires.tsv',encoding='utf8') if not l.startswith('#') and l.strip()]; D=[dict(zip(F[0],x)) for x in F[3:]]
f=lambda s:float(s) if s.strip() else float('nan')
L=[d for d in D if f(d['DEJ2000'])>-30 and max(f(d['startW1']),f(d['startW2']))>58150]; print(len(D),len(L),flush=True)
P='irhunt.json'; O=json.load(open(P)) if os.path.exists(P) else {}
for i,d in enumerate(L):
    n=d['Name'].strip()
    if n not in O:
        j=cone(f(d['RAJ2000']),f(d['DEJ2000']),1.6)
        if 'err' in j: print('ERR',n,flush=True); continue
        O[n]=[(round(a,5),round(e,5),{str(s):q for s,q in table(V).items()},fine(V)) for a,e,V in groups(j)]
    for a,e,T,R in O[n]:
        h=hits({int(k):v for k,v in T.items()}); g=fh(R)
        if h or g: print('HIT',n,a,e,'z',d['z'].strip(),'TNS',d['TNSname'].strip(),d['TNSobjtype'].strip(),'IR start %.2f str %s'%(2018+(f(d['startW1'])-58119)/365.25,d['strengthW1'].strip()),'season',h,'fine',g[:5],len(g),flush=True)
    if i%25==0: json.dump(O,open(P,'w'),default=float); print(i,flush=True)
json.dump(O,open(P,'w'),default=float); print('END')
