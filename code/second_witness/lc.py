# ZTF DR24 light curves through the SNAD service, one at a time, cached
import json,urllib.request,os,time,sys
os.makedirs('lc',exist_ok=True)
def get(i,ra,dec,rad=1.5):
    f=f'lc/{i}.json'
    if os.path.exists(f): return json.load(open(f))
    u=f'https://db.ztf.snad.space/api/v3/data/dr24/circle/full/json?ra={ra:.6f}&dec={dec:.6f}&radius_arcsec={rad}'
    for k in range(3):
        try: d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research script'}),timeout=60));break
        except urllib.error.HTTPError as e:
            if e.code==404: d={};break
            d=None;time.sleep(5)
        except Exception as e: d=None;time.sleep(5)
    if d is None: return None
    r={k:dict(f=v['meta']['filter'],n=v['meta']['nobs'],t=[round(x['mjd'],5) for x in v['lc']],m=[round(x['mag'],4) for x in v['lc']],e=[round(x['magerr'],4) for x in v['lc']]) for k,v in d.items()}
    json.dump(r,open(f,'w'));return r
if __name__=='__main__':
    import numpy as np;from geo import *
    o=load();g=geom(o);p=np.maximum(g['p1'],g['p2']);dep=np.minimum(1,(g['R2']/g['R1'])**2)
    k=(o['dec']>-28)&(o['gm']>13)&(o['gm']<18)&(g['st']<8)&(p>.3)&(dep>.04)&(o['type']!='OrbitalPoorlyConstrained');j=np.where(k)[0];print(len(j),'fit the rules of',len(k),flush=True)
    j=j[np.argsort(-p[j])][:int(sys.argv[1])];t=time.time();n=0
    json.dump([int(x) for x in o['id'][j]],open(f'pick_{sys.argv[1]}.json','w'))
    for q in j:
        d=get(o['id'][q],o['ra'][q],o['dec'][q]);n+=d is not None and len(d)>0
    print('LCEND',n,'with data',round(time.time()-t),'s',flush=True)
