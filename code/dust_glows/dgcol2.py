# one late colour per clean flash (25-320 days after the brightest point), same test on known supernovae / torn stars of the register among the 36 'T' hits
import json,csv,numpy as np,irplot as P
from dgcol import ratio
C=json.load(open('ir/class.json')); E=json.load(open('ir/ebv.json')); yr=lambda t:2018+(t-58119)/365.25; O={}
import re,urllib.request
for d in C:
    n=d['n'].split()[-1]
    if d['cls']=='Q': continue
    if n not in E:
        try: s=urllib.request.urlopen(urllib.request.Request(f"https://irsa.ipac.caltech.edu/cgi-bin/DUST/nph-dust?locstr={d['ra']}+{d['de']}+equ+j2000",headers={'User-Agent':'research script'}),timeout=60).read().decode(); E[n]=float(re.search(r'<meanValueSandF>\s*([\d.]+)',s).group(1))
        except Exception: continue
    b=max((b for b in 'gr' if b in d),key=lambda b:d[b]['peak']/d[b]['err'],default=None)
    if not b: continue
    f=10**(.4*.9*E[n]); q=lambda t,i0=d['ir']:(yr(t)>i0+2.2)|(yr(t)<i0-1.3); Z=P.ztf(d['n'],12,q); tp=58119+(d[b]['year']-2018)*365.25; k=ratio(Z,tp+25,tp+320,f); O[n]=dict(cls=d['cls'],late=k and [float(k[0]),float(k[1]),k[2]],tns=d['tns']); 
json.dump(E,open('ir/ebv.json','w')); json.dump(O,open('ir/col2.json','w'))
for c in 'AT':
    print('==',c); 
    for n,o in sorted(O.items(),key=lambda x:-(x[1]['late'] or [0])[0]):
        if o['cls']==c: print(n,o['late'],[t[:2] for t in o['tns']])
