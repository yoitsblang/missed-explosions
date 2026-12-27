# every repeating star: exact dates, TESS months that cover an eclipse, VSX, numbers in Zenodo records
import json,os,time,sys,numpy as np
from ana import *; from tess import *; from vsx import vs
o=load();g=geom(o);ix={i:k for k,i in enumerate(o['id'])};F=json.load(open('fin.json'));Z=json.load(open('zen/idx.json'));C=json.load(open('cat.json')) if os.path.exists('cat.json') else {}
for s in F:
    i=s['id'];k=ix[i];c=C.setdefault(str(i),{});c.update(id=i,ra=float(o['ra'][k]),dec=float(o['dec'][k]),G=float(o['gm'][k]),PG=float(o['period'][k]),ePG=float(o['period_error'][k]),ecc=float(o['eccentricity'][k]) if 'eccentricity' in o else None,K=s['K'],ev=s['ev'],nt=s['nt'],nl=s['nl'],zen=Z.get(str(i),[]))
    if 'vsx' not in c or c['vsx']=='FAILED': c['vsx']=vs(c['ra'],c['dec']);time.sleep(.4)
    sec=sectors(i,c['ra'],c['dec']);H=[]
    for j,K in enumerate(s['K']):
        if not K: continue
        for h in hits(sec or [],K['T'],K['P'],K['eT'],K['eP']):
            # number the orbits from the reference night of the fit
            H.append((j+1,h[0],round(h[2],2),round(float(h[3]),2)))
    c['tess']=H;json.dump(C,open('cat.json','w'),default=float)
    q=[a for a in s['K'] if a][0];print(i,'G%.1f'%c['G'],'P %.3f'%q['P'],'orbits',[a['orb'] if a else 0 for a in s['K']],'depth',round(np.median([e[2] for e in s['ev']]),2),'len %.1f'%g['d1'][k],'VSX',c['vsx'][:1],'TESS',[x[:3] for x in H][:4],'ZEN',c['zen'][:3],flush=True)
