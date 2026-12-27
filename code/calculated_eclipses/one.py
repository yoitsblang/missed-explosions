# stars with one eclipse night (or one orbit) in ZTF: which TESS months cover another passage (Gaia's period), then cutouts and centres
import json,os,time,sys,numpy as np
from ana import *; from tess import *; from tcen import cen
o=load();g=geom(o);ix={i:k for k,i in enumerate(o['id'])};S=json.load(open('ana_now.json'));rep={s['id'] for s in json.load(open('fin.json'))};R=json.load(open('one.json')) if os.path.exists('one.json') else {}
t00=time.time();n=0
for s in S:
    i=s['id'];k=ix[i]
    if i in rep or s['low']<1 or s['nl']>.01*s['nt']+2+12*(g['d1'][k]>5) or str(i) in R: continue
    P=o['period'][k];sP=o['period_error'][k];E=[]
    for e in s['ev']:
        for j in(1,2):
            m=round((e[0]-T0-g[f't{j}'][k])/P);w=2*np.sqrt(g['st'][k]**2+(m*sP)**2)+g[f'd{j}'][k]/2+.3
            if abs(e[2+j])<w: E.append((e[0],j,e[2],e[1]))
    if not E: continue
    sec=sectors(i,float(o['ra'][k]),float(o['dec'][k]));H=[]
    for x,j,d,f in E:
        du=max(g[f'd{j}'][k],.2)
        for h in hits(sec or [],x,P,du/2.5,sP):
            if h[3]<4 and h[1]!=0: H.append((h[0],h[1],h[2],h[3],j,du,d))
    r=dict(E=E,H=[],P=float(P),sP=float(sP))
    for h in H[:4]:
        try: t,F,q=cut(i,float(o['ra'][k]),float(o['dec'][k]),h[0],9)
        except Exception as ex: r['H'].append(('ERR',h[0],str(ex)[:60]));continue
        t,f,b=lcurve(t,F,q);c=cen(t,f,h[2],max(.6,2.5*h[3]),h[5]);r['H'].append((h[0],h[1],round(h[2],2),round(float(h[3]),2),h[4],{a:(np.round(v,4).tolist()) for a,v in c.items()} if c else None))
    R[str(i)]=r;json.dump(R,open('one.json','w'),default=float);n+=1;print(i,'P %.1f+-%.2f'%(P,sP),'G%.1f'%o['gm'][k],'low',[(round(e[0],1),e[1],round(e[2],2)) for e in E][:4],'| TESS',[(h[0],h[2],h[3],(h[5] or {}).get('T'),(h[5] or {}).get('dep'),(h[5] or {}).get('rms'),(h[5] or {}).get('cover')) if h[0]!='ERR' else h for h in r['H']],flush=True)
    if time.time()-t00>float(sys.argv[1]): print('TIME');break
