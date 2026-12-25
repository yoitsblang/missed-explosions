# ZTF alert objects within 1.5" of each accepted star-that-was-a-supernova -> sr/alerce.json {id:[[oid,ndet,first,last,sep]]}
import sys,json,os,time,math,urllib.request; sys.path.append('F:/Clusters/nova/holes'); sys.path.append('F:/Clusters/nova/holes/sr'); import fsel
F='F:/Clusters/nova/holes/sr/alerce.json'; O=json.load(open(F)) if os.path.exists(F) else {}
for v in fsel.all():
    i=v['id']
    if v['why'] or i in O: continue
    try: J=json.loads(urllib.request.urlopen(urllib.request.Request(f"https://api.alerce.online/ztf/v1/objects?ra={v['ra']}&dec={v['dec']}&radius=2.5&page_size=20",headers={'User-Agent':'research script'}),timeout=40).read())
    except Exception as e: print(i,repr(e)[:80]); continue
    O[i]=[[x['oid'],x['ndet'],round(x['firstmjd']),round(x['lastmjd']),round(math.hypot((x['meanra']-v['ra'])*math.cos(math.radians(v['dec'])),x['meandec']-v['dec'])*3600,2)] for x in J['items']]; json.dump(O,open(F,'w')); time.sleep(.5)
print(len(O)); [print(k,v) for k,v in O.items() if v]
