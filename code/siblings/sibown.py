# our events against all unregistered ZTF objects (left.json), 1"-20", other year -> sibown.json
import json,csv,math,numpy as np
R='../../'; L=json.load(open('../../unrep/left.json')); L.sort(key=lambda x:x['meandec']); D=np.array([x['meandec'] for x in L]); A=np.array([x['meanra'] for x in L]); J=json.load(open('../../unrep/judged.json')); O=[]; own=set()
E=[]
for f in('supernovae/list','supernovae/small_galaxies','hidden_2018/list','filed_as_stars/list','never_registered/list','never_registered/possible'):
    for r in csv.DictReader(open(R+f+'.csv',encoding='utf8')): E.append((f,r.get('name') or r['ztf_object'],r.get('ztf_object') or '',float(r['ra_deg']),float(r['dec_deg']),(r.get('brightest_visit') or r.get('brightest_seen') or r.get('brightest_about') or '')[:10]))
own={e[2] for e in E if e[2]}; iso=lambda m:__import__('datetime').date.fromordinal(int(m)+678576).isoformat()
for f,n,o,a,d,t in E:
    p,q=np.searchsorted(D,[d-25/3600,d+25/3600]); s=np.hypot(((A[p:q]-a+180)%360-180)*math.cos(math.radians(d)),D[p:q]-d)*3600
    for k in np.where(s<25)[0]:
        x=L[p+k]
        if x['oid']==o or x['oid'] in o or s[k]<.6: continue
        O.append(dict(f=f,n=n,o=o,ra=a,dec=d,t=t,sep=round(float(s[k]),1),oid=x['oid'],nd=x['ndet'],t0=iso(x['firstmjd']),t1=iso(x['lastmjd']),st=x['stellar'],p=round(x.get('probability') or 0,2),why=(J.get(x['oid']) or {}).get('why','-'),own=x['oid'] in own,r2=x['meanra'],d2=x['meandec']))
O.sort(key=lambda x:x['sep']); json.dump(O,open('sibown.json','w')); print(len(O))
for x in O: print(x['f'].split('/')[0][:5],x['n'],x['o'] if x['o']!=x['n'] else '','%.5f %+.5f'%(x['ra'],x['dec']),x['t'],'|',x['sep'],x['oid'],'n',x['nd'],x['t0'],x['t1'],'st' if x['st'] else '',x['p'],x['why'],'OWN' if x['own'] else '')
