import json,math,sys; from viz2 import rows; import urllib.request,urllib.parse; sys.path.insert(0,'TOOLS/infall')
P={n:(v[0],v[1]) for n,v in {'J0304-6020':(46.1515,-60.3482),'J2331-0836':(352.8658,-8.6121),'J2309-1512':(347.4918,-15.2019),'J1040+6711':(160.1677,67.1917),'J0712+3142':(108.2353,31.7060),'J1418+6702':(214.6939,67.0424),'J2330+3937':(352.6161,39.6210),'J1728+0916':(262.2476,9.2697),'J0219+4828':(34.9536,48.4683)}.items()}
def dg(s,h):
    p=[float(q) for q in s.split()]; v=abs(p[0])+(p[1]/60+p[2]/3600 if len(p)>2 else 0); return (-v if s.strip()[0]=='-' else v)*(15 if h and len(p)>2 else 1)
near=lambda a,b,c,d:math.hypot(((a-c+180)%360-180)*math.cos(math.radians(b)),b-d)*3600
R=[v for v in rows('J/A+A/708/A363').values()][0]
for n,(a,d) in P.items(): print(n,'QUBRICS Gaia list:',[(r['Gmag'],r['QOP'],r['zQUG']) for r in R if near(a,d,dg(r['RA_ICRS'],1),dg(r['DE_ICRS'],0))<4])
for s in ('J/A+A/683/A34','V/164/dr5','V/162/catalog','J/ApJS/271/54','VII/294/catalog','I/381/crf4','J/A+A/685/A111'):
    for n,(a,d) in P.items():
        try:
            u='https://vizier.idia.ac.za/viz-bin/asu-tsv?'+urllib.parse.urlencode({'-source':s,'-c':f'{a} {d}','-c.rs':4,'-out.max':2}); t=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research script'}),timeout=30).read().decode('utf8','replace'); L=[l for l in t.splitlines() if l and l[0]!='#']
            if len(L)>3: print(s,n,dict(zip([x.strip() for x in L[0].split('\t')],[x.strip() for x in L[3].split('\t')])))
        except Exception as e: print(s,n,repr(e)[:60]); break
from spg import post
for n,(a,d) in P.items():
    dr=2/3600/math.cos(math.radians(d)); b=dict(outfields=['redshift','spectype','data_release','redshift_warning'],search=[['ra',a-dr,a+dr],['dec',d-2/3600,d+2/3600]])
    try: q=post('find',dict(limit=10),b,t=60); print('spectra archive',n,(q[1:] if isinstance(q,list) else q.get('records'))[:4],flush=True)
    except Exception as e: print('spectra archive',n,repr(e)[:80])
