import json,numpy as np,re
F=json.load(open('final.json')); T=[l.rstrip('\n').split('\t') for l in open('lit_J_ApJS_217_11.tsv',encoding='utf8') if l.strip() and l[0]!='#']
h=None; tab={}; name='';
for l in open('lit_J_ApJS_217_11.tsv',encoding='utf8'):
    if l.startswith('#Name:'): name=l.split()[1]; h=None; continue
    if l[0]=='#' or not l.strip(): continue
    r=l.rstrip('\n').split('\t')
    if h is None: h=[x.strip() for x in r]; tab[name]=[]; continue
    if len(r)==len(h): tab[name].append(dict(zip(h,[x.strip() for x in r])))
for n,t in tab.items(): print(n,len(t),list(t[-1])[:14] if t else None)
for n,t in tab.items():
    k=[x for x in t if x.get('_RA') and re.match(r'^[\d.]+$',x['_RA'])]
    if not k: continue
    ra=np.array([float(x['_RA']) for x in k]); de=np.array([float(x['_DE']) for x in k]); c=0
    for o in F:
        d=np.hypot((ra-o['ra'])*np.cos(np.radians(o['dec'])),de-o['dec'])*3600; i=d.argmin()
        if d[i]<3: c+=1; print(n,round(o['ra'],4),round(o['dec'],4),o['v_he3889'],{a:b for a,b in list(k[i].items())[:9]})
    print(n,'matched',c)
