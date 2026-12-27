# entries whose first detection is an asteroid but which were filed long after: what happened later at that place?
import json,numpy as np,urllib.request,time,datetime as dt
from sel import good; from ana import M,Z
O=json.load(open('cand_real.json')); S={}
for x in O:
    if good(x,2.5):
        x['lag']=(dt.date.fromisoformat(M[x['n']][7])-dt.date.fromisoformat(x['date'][:10])).days
        if x['lag']>25 and 'ZTF' in x['inn']: S.setdefault(x['n'],x)
def get(u):
    for i in range(4):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research script'}),timeout=40))
        except Exception as e: err=e; time.sleep(2)
    return {'err':str(err)}
out=[]
for x in sorted(S.values(),key=lambda x:-x['lag']):
    r=get(f"https://api.alerce.online/ztf/v1/objects/?ra={Z[x['n'],1]}&dec={Z[x['n'],2]}&radius=3&page_size=20"); L=[]
    for it in r.get('items',[]):
        l=get(f"https://api.alerce.online/ztf/v1/objects/{it['oid']}/lightcurve")
        L+=[(d['mjd'],d['fid'],round(d['magpsf'],2),d['isdiffpos'],it['oid']) for d in l.get('detections',[])]
    L.sort(); mj=Z[x['n'],0]-2400000.5; near=[a for a in L if abs(a[0]-mj)<1.5]; late=[a for a in L if a[0]>mj+20]; early=[a for a in L if a[0]<mj-1.5]
    x['L']=L; out.append(x)
    f=lambda m:(dt.datetime(1858,11,17)+dt.timedelta(m)).strftime('%Y-%m-%d')
    print(x['name'],x['typ'] or '-','lag',x['lag'],x['rock'],'| that night',len(near),'before',len(early),'later',len(late),'nights',len({int(a[0]) for a in late}),(f(late[0][0]),f(late[-1][0]),'best',min(a[2] for a in late)) if late else '','oids',sorted({a[4] for a in L}),flush=True)
json.dump(out,open('birth.json','w'),default=float)
