# supernova light frozen into the ZTF reference picture: afterwards every ZTF detection at that spot is negative. ghost.py -> ghost.json {name:[...objects within 2.5"]}
import json,csv,math,time,os,urllib.request,urllib.parse
P='F:/Clusters/nova/sn/'; D='C:/Users/HP-Omen/Documents/Sky Hunt/missed-explosions/supernovae/'
L=[(r['name'],r['gaia_dr4'],float(r['ra_deg']),float(r['dec_deg']),r['brightest_visit']) for f in('list.csv','small_galaxies.csv') for r in csv.DictReader(open(D+f,encoding='utf8'))]+[(r['name'],r['gaia_dr4_id'],float(r['ra']),float(r['dec']),r['brightest']) for r in csv.DictReader(open(P+'brk3/events.csv'))]
f=P+'ghost.json'; O=json.load(open(f)) if os.path.exists(f) else {}
def g(u):
    for k in range(3):
        try: r=json.load(urllib.request.urlopen(urllib.request.Request('https://api.alerce.online/ztf/v1/'+u,headers={'User-Agent':'research script'}),timeout=50)); time.sleep(1); return r
        except Exception as e: print(u[:60],repr(e)[:70],flush=True); time.sleep(8)
for n,i,a,d,b in L:
    if d<-30 or i in O: continue
    r=g(f'objects?ra={a}&dec={d}&radius=2.5&page_size=10')
    if r is None: continue
    H=[]
    for o in r.get('items',[]):
        q=g(f"objects/{o['oid']}/lightcurve")
        if q is None: continue
        T=q['detections']; s=math.hypot((o['meanra']-a)*math.cos(math.radians(d)),o['meandec']-d)*3600; y=[2018+(x['mjd']-58119)/365.25 for x in T]
        H.append(dict(oid=o['oid'],arcsec=round(s,2),n=len(T),neg=sum(str(x['isdiffpos']) in('-1','f') for x in T),first=round(min(y),2),last=round(max(y),2),mag=round(sorted(x['magpsf'] for x in T)[len(T)//2],1)))
    O[i]=dict(name=n,brightest=b,obj=H); json.dump(O,open(f,'w')); print(n,b,H if H else '-',flush=True)
print('END',len(O),flush=True)
