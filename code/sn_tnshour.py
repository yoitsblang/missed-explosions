# match both public lists with the register's hourly files of today (UT hours given) ; reports within 60"
import urllib.request,zipfile,io,csv,math,time,sys
P='F:/Clusters/nova/sn/'; D='C:/Users/HP-Omen/Documents/Sky Hunt/missed-explosions/supernovae/'; H={'User-Agent':'tns_marker{"tns_id":0,"type":"guest","name":"Claude (AI research assistant)"}'}
L=[r for f in('list.csv','small_galaxies.csv') for r in csv.DictReader(open(D+f,encoding='utf8'))]; tot=0
for h in sys.argv[1:]:
    try: b=urllib.request.urlopen(urllib.request.Request(f'https://www.wis-tns.org/sites/default/files/tns_public_objects/tns_public_objects_{h}.csv.zip',headers=H),timeout=60).read()
    except Exception as e: print(h,repr(e)[:80]); time.sleep(3); continue
    z=zipfile.ZipFile(io.BytesIO(b)); f=io.TextIOWrapper(z.open(z.namelist()[0]),encoding='utf8'); head=f.readline().strip(); n=0
    for q in csv.DictReader(f):
        n+=1
        for r in L:
            x=math.hypot(((float(q['ra'])-float(r['ra_deg'])+180)%360-180)*math.cos(math.radians(float(r['dec_deg']))),float(q['declination'])-float(r['dec_deg']))*3600
            if x<60: print('  HIT',r['name'],round(x,1),q['name_prefix']+q['name'],q['discoverydate'],q.get('reporters'),q.get('time_received'))
    print(h,head,n,'rows'); time.sleep(3)
