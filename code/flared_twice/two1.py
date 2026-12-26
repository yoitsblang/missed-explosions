# two separate short flares under one ZTF name -> two1.json   (local files d/ and dl/ only)
import json,os,numpy as np,collections
P='../../unrep/'; L={x['oid']:x for x in json.load(open(P+'left.json'))}; R={}; C=collections.Counter()
for o,x in L.items():
    if x['lastmjd']-x['firstmjd']<=180: continue
    F=next((P+k+'/'+o+'.json' for k in('dl','d') if os.path.exists(P+k+'/'+o+'.json')),None)
    if not F: C['nofile']+=1; continue
    try: d=json.load(open(F))
    except Exception: C['bad']+=1; continue
    D=[z for z in d['det'] if z.get('magpsf') and z['fid'] in(1,2,3)]
    if len(D)<8: C['few']+=1; continue
    C['read']+=1
    pos=[z for z in D if z['isdiffpos'] in(1,'1','t')]; neg=len(D)-len(pos)
    if neg>max(1,.06*len(D)): C['neg']+=1; continue
    T=sorted(pos,key=lambda z:z['mjd']); ep=[[T[0]]]
    for z in T[1:]:
        if z['mjd']-ep[-1][-1]['mjd']>120: ep.append([z])
        else: ep[-1].append(z)
    big=[e for e in ep if len(e)>=4 and len({int(z['mjd']) for z in e})>=3]
    if len(big)!=2 or sum(map(len,big))<.9*len(T) or len(ep)>3: C['notwo']+=1; continue
    s=[e[-1]['mjd']-e[0]['mjd'] for e in big]
    if min(s)<5 or max(s)>170: C['len']+=1; continue
    r=dict(oid=o,n=len(D),neg=neg,ep=[])
    for e in big:
        q=dict(t0=e[0]['mjd'],t1=e[-1]['mjd'],n=len(e),ra=float(np.median([z['ra'] for z in e])),dec=float(np.median([z['dec'] for z in e])),rb=float(np.median([z.get('rb') or 0 for z in e])),b={})
        for f in(1,2,3):
            m=[(z['magpsf'],z['mjd']) for z in e if z['fid']==f]
            if m: k=min(m); q['b'][f]=[round(k[0],2),round(k[1]-e[0]['mjd'],1),len(m)]
        r['ep'].append(q)
    a,b=r['ep']; r['sep']=round(float(np.hypot((a['ra']-b['ra'])*np.cos(np.radians(a['dec'])),a['dec']-b['dec'])*3600),2); r['gap']=round(b['t0']-a['t1'])
    lim=[(z[0],z[2]) for z in d['non'] if z[2] and z[1] in(1,2)]; r['nlim']=sum(a['t1']+20<t<b['t0']-10 and l>19.8 for t,l in lim)
    z=T[0]; r['star']=[z.get(k) for k in('sgscore1','distpsnr1','srmag1','distnr','magnr')]; r['x']=x; R[o]=r; C['KEEP']+=1
json.dump(R,open('two1.json','w')); print(C); print('sep>0.8',sum(r['sep']>.8 for r in R.values()))
g=[r for r in R.values() if r['star'][0] is None or r['star'][0]<.6 or (r['star'][1] or 0)>1.5]; print('galaxy-like',len(g))
