# every star once: ask ALeRCE for ALL object numbers within 2.5 arcsec, fetch all their light curves, store them together -> lc/<first number>.json
import json,urllib.request,time,os,numpy as np
from concurrent.futures import ThreadPoolExecutor as TP
S=json.load(open('../sel.json'));N=json.load(open('../../cv/cv2.json'));A=[dict(o=s[0],name=s[1],ty=s[2],ra=s[5],de=s[6],n=s[4]) for s in S]+[dict(o=x['o'],name='',ty='candidate (this project)',ra=x['ra'],de=x['dec'],n=x['n']) for x in N]
A.sort(key=lambda a:-a['n']);G=[];cell={}
for a in A:
    k=(int(a['de']*100));hit=None
    for q in(k-1,k,k+1):
        for g in cell.get(q,[]):
            if np.hypot((g['ra']-a['ra'])*np.cos(np.radians(a['de'])),g['de']-a['de'])*3600<2.5: hit=g
    if hit: hit['o2'].append(a['o']);hit['name']=hit['name'] or a['name'];hit['ty']=a['ty'] if hit['ty'].startswith('cand') else hit['ty']
    else: a['o2']=[a['o']];G.append(a);cell.setdefault(k,[]).append(a)
json.dump(G,open('groups.json','w'));print(len(A),'numbers ->',len(G),'stars',flush=True);t0=time.time()
def js(u):
    for k in range(5):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research script'}),timeout=60))
        except Exception as e: time.sleep(4*(k+1))
    return None
def g(a):
    p=f"lc/{a['o']}.json"
    if os.path.exists(p): return 0
    c=js(f"https://api.alerce.online/ztf/v1/objects?ra={a['ra']:.6f}&dec={a['de']:.6f}&radius=2.5&page_size=30");o=set(a['o2'])
    if c is None: return -1
    o|={x['oid'] for x in c.get('items',[])};det=[];non=[]
    for q in sorted(o):
        D=js(f'https://api.alerce.online/ztf/v1/objects/{q}/lightcurve')
        if D is None: return -1
        det+=[[round(z['mjd'],5),z['fid'],round(z['magpsf'],3),1 if z['isdiffpos'] in(1,'1','t') else -1,1 if z.get('has_stamp') or z.get('candid') and not z.get('parent_candid') else 0,q] for z in D.get('detections',[])]
        non+=[(round(z['mjd'],4),z['fid'],round(z['diffmaglim'],2)) for z in D.get('non_detections',[]) if z['diffmaglim']]
    json.dump(dict(oids=sorted(o),det=sorted(det,key=lambda z:z[0]),non=sorted(set(non))),open(p,'w'));return 1
if __name__=='__main__':
    print({k:v for k,v in js('https://api.alerce.online/ztf/v1/objects/ZTF18abajtog/lightcurve')['detections'][-1].items()},flush=True);c={0:0,1:0,-1:0}
    with TP(3) as p:
        for i,r in enumerate(p.map(g,G)):
            c[r]+=1
            if i%100==0: print(i,len(G),c,round(time.time()-t0),flush=True)
    print('END',c,round(time.time()-t0))
