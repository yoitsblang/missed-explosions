# control: how often does an ordinary quiet galaxy of the same brightness and the same patch of sky show a short ZTF core flash?  -> ctl_gal.json, ctl.json
import json,sys,os,csv,io,math,time,urllib.request,urllib.parse; sys.path[:0]=['../../holes','../..']; from dl import dl
T=[t for t in json.load(open('tab.json')) if t['dec']>-28 and t['r']<21]; print('hosts north',len(T),'known',sum(t['known'] for t in T),flush=True)
F='ctl_gal.json'; G=json.load(open(F)) if os.path.exists(F) else {}
for t in T:
    if t['n'] in G: continue
    for tab in ('ls_dr10','ls_dr9'):
        s=dl(f"select ra,dec,mag_r,mag_w1,mag_w2,type from {tab}.tractor where q3c_radial_query(ra,dec,{t['ra']},{t['dec']},0.45) and mag_r between {t['r']-.4} and {t['r']+.4} and type!='PSF' and type!='DUP' and snr_w2>5 and mag_w1-mag_w2<-0.2 and brick_primary=1 limit 60",60)
        if s.startswith('ERR'): print(t['n'],s[:80],flush=True); break
        R=[r for r in csv.DictReader(io.StringIO(s)) if math.hypot((float(r['ra'])-t['ra'])*math.cos(math.radians(t['dec'])),float(r['dec'])-t['dec'])*3600>20]
        if R: break
    else: R=[]
    if s.startswith('ERR'): continue
    G[t['n']]=[(round(float(r['ra']),6),round(float(r['dec']),6),round(float(r['mag_r']),2)) for r in R]; json.dump(G,open(F,'w'))
print('fields',len(G),'control galaxies',sum(map(len,G.values())),flush=True)
F2='ctl.json'; C=json.load(open(F2)) if os.path.exists(F2) else {}
def alerce(a,d,r=1.5):
    u='https://api.alerce.online/ztf/v1/objects?'+urllib.parse.urlencode(dict(ra=a,dec=d,radius=r,page_size=20))
    for k in range(5):
        try: return json.loads(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research script'}),timeout=60).read())['items']
        except Exception as e: time.sleep(3+4*k); er=repr(e)[:60]
    raise RuntimeError(er)
import random; random.seed(1); L=[]
for n,v in G.items(): v=list(map(tuple,v)); random.shuffle(v); L+=[(n,g) for g in v[:60]]
random.shuffle(L); print('to ask',len(L),flush=True)
for j,(n,g) in enumerate(L):
    k=f'{g[0]}_{g[1]}'
    if k in C: continue
    try: C[k]=[(x['oid'],x['ndet'],x['firstmjd'],x['lastmjd'],x['meanra'],x['meandec']) for x in alerce(g[0],g[1])]
    except Exception as e: print('fail',k,e,flush=True); continue
    if j%25==0: json.dump(C,open(F2,'w'))
json.dump(C,open(F2,'w')); print('END',len(C),'with any alerts',sum(bool(v) for v in C.values()),flush=True)
for k,v in C.items():
    for x in v:
        if x[1]>=5 and x[3]-x[2]<200: print(k,x)
