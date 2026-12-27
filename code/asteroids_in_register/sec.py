# later detections of the asteroid entries -> ent_sec.npz : did a second asteroid make them?
import json,re,time,urllib.request,numpy as np
C=json.load(open('cand_real.json'))+json.load(open('cand_rest.json')); D=json.load(open('zdet.json')); O=D['O']
from sel import good
from ana import M,Z
def get(u):
    for i in range(4):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research script'}),timeout=40))
        except Exception as e: time.sleep(2)
    return {}
R=[];N=[];done=set()
for x in C:
    if not good(x,2.5) or x['n'] in done: continue
    done.add(x['n'])
    for z in re.findall(r'ZTF\d\d[a-z]{7}',x['inn']):
        o=O.get(z)
        if not o or o[2]-o[1]<.3: continue
        l=get(f"https://api.alerce.online/ztf/v1/objects/{z}/lightcurve").get('detections',[])
        for d in l: R.append((d['mjd']+2400000.5,d['ra'],d['dec'],d['magpsf'])); N.append([x['name'],x['typ'],'ZTF','',str(round(d['mjd'],4)),str(d['fid']),z,x['rock'],d['isdiffpos'],d.get('drb'),x['lag'] if 'lag' in x else None])
np.savez('ent_sec.npz',e=np.array(R)); json.dump(N,open('ent_sec.json','w')); print(len(R),len({n[0] for n in N}))
