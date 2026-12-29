import json,math; from load import *
O=json.load(open('sparcl.json')); E=json.load(open('evid.json')); lr=lambda a,b:math.log((1+a)/(1+b)); L=sorted([t for t in T if fl(t['beta-max'])],key=lambda t:-fl(t['beta-max'])); n=g=0
for k,t in enumerate(L,1):
    z=fl(t['z']); v=O.get(t['ID']) or []
    if z is None: print(k,t['ID'],'no z',[(x['data_release'],x['spectype'],round(x['redshift'],4),x['redshift_warning']) for x in v]); continue
    if not v: continue
    q=[x for x in v if x['spectype']!='STAR']; n+=1; ok=any(abs(lr(x['redshift'],z))<.01 for x in q); g+=ok
    if not ok or any(abs(lr(x['redshift'],z))>.01 and x['redshift_warning']==0 and x['spectype']!='STAR' for x in q): print(k,t['ID'],t['OName'],'beta',t['beta-max'],'z',z,'ok' if ok else '--',[(x['data_release'],x['spectype'],round(x['redshift'],4),x['redshift_warning']) for x in v])
print(n,g)
