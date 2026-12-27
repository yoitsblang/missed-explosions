import json,time,urllib.request,datetime as dt
from late import L,A
from ana import Z
def get(u):
    for i in range(4):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research script'}),timeout=40))
        except Exception as e: err=e; time.sleep(2)
    return {}
f=lambda m:(dt.datetime(1858,11,17)+dt.timedelta(m)).strftime('%Y-%m-%d'); out={}
for i,m,lag,y in L:
    if not m[1]: continue
    r=get(f"https://api.alerce.online/ztf/v1/objects/?ra={Z[i,1]}&dec={Z[i,2]}&radius=3&page_size=20"); D=[]
    for it in r.get('items',[]):
        l=get(f"https://api.alerce.online/ztf/v1/objects/{it['oid']}/lightcurve"); D+=[(d['mjd'],d['fid'],round(d['magpsf'],2),d['isdiffpos'],it['oid'],round(d.get('ra',0),5),round(d.get('dec',0),5),d.get('distnr'),d.get('rb'),d.get('drb')) for d in l.get('detections',[])]
    D.sort(); out[m[0]]=D; print('\n',m[0],m[1],'listed',m[4][:16],round(Z[i,3],2),'filed',m[7],m[6],'AST '+A[i]['rock'] if i in A else '')
    # episodes: gaps > 100 d
    ep=[]
    for d in D:
        if ep and d[0]-ep[-1][-1][0]<100: ep[-1].append(d)
        else: ep.append([d])
    for e in ep: b=min(e,key=lambda d:d[2]); print('   ',f(e[0][0]),'to',f(e[-1][0]),'n',len(e),'nights',len({int(d[0]) for d in e}),'neg',sum(d[3]<0 for d in e),'best',b[2],'drb',[d[9] and round(d[9],2) for d in e[:3]],flush=True)
json.dump(out,open('typed.json','w'))
