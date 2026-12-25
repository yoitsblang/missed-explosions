# public ZTF light curves within 1" of each clean hole, from the open SNAD service (db.ztf.snad.space; copy of the ZTF data release) -> sl/<oid>.json {zoid:{f,field,ra,dec,lc:[[mjd,mag,err]]}}.  snad.py <seconds>.  one request at a time
import json,os,sys,time,urllib.request,urllib.error,clean
P='F:/Clusters/nova/holes/'
def get(o,a,d,R=1.0):
    f=P+f'sl/{o}.json'
    if os.path.exists(f): return 1
    u=f'https://db.ztf.snad.space/api/v3/data/latest/circle/full/json?ra={a:.6f}&dec={d:.6f}&radius_arcsec={R}'
    for k in range(2):
        try: j=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research script'}),timeout=25)); break
        except urllib.error.HTTPError as e:
            if e.code==404: j={}; break
            er=e; time.sleep(3)
        except Exception as e: er=e; time.sleep(3)
    else: print(o,repr(er)[:90],flush=True); return 0
    json.dump({z:dict(f=v['meta']['filter'],field=v['meta']['fieldid'],ra=v['meta']['coord']['ra'],dec=v['meta']['coord']['dec'],lc=[[round(p['mjd'],4),round(p['mag'],3),round(p['magerr'],3)] for p in v['lc']]) for z,v in j.items()},open(f,'w')); return 1
if __name__=='__main__':
    t0=time.time(); lim=float(sys.argv[1]); n=[0,0]; W=clean.table(); L=[(o,w) for o,w in W.items() if w['H'] and w['neg']>=.97 and abs(w['b'])>=10 and not os.path.exists(P+f'sl/{o}.json')]; import known; K=known.best([(o,w['ra'],w['dec']) for o,w in L],3); L=[x for x in L if x[0] not in K]; print('to ask',len(L),'(known ones skipped:',len(K),')',flush=True)
    L.sort(key=lambda x:(not any(h['end'] for h in x[1]['H']),x[1]['first']))
    for o,w in L:
        if time.time()-t0>lim: print('time up'); break
        n[get(o,w['ra'],w['dec'])]+=1; time.sleep(.15)
        if sum(n)%50==0: print(sum(n),'ok',n[1],round(time.time()-t0),'s',flush=True)
    print('END ok',n[1],'failed',n[0],flush=True)
