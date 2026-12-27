# the same light law in every big survey separately, from the measurements in the Minor Planet Center's archive; r and Delta from JPL Horizons
import json,urllib.request,sys,re,numpy as np,collections,time
from s2a import fit
def obs(n):
    q=json.dumps({"desigs":[str(n)],"output_format":["OBS80"]}).encode();d=json.load(urllib.request.urlopen(urllib.request.Request('https://data.minorplanetcenter.net/api/get-obs',data=q,headers={'Content-Type':'application/json','User-Agent':'research script'},method='GET'),timeout=100));return d[0]['OBS80'].split('\n')
def eph(n,a,b):
    u=f"https://ssd.jpl.nasa.gov/api/horizons.api?format=text&COMMAND='{n}%3B'&OBJ_DATA='NO'&MAKE_EPHEM='YES'&EPHEM_TYPE='OBSERVER'&CENTER='500@399'&START_TIME='{a}'&STOP_TIME='{b}'&STEP_SIZE='2d'&QUANTITIES='19,20,24,31'&CSV_FORMAT='YES'&CAL_FORMAT='JD'"
    s=urllib.request.urlopen(u,timeout=100).read().decode();L=s[s.index('$$SOE')+6:s.index('$$EOE')].strip().split('\n');return np.array([[float(x) for x in (l.split(',')[0],*l.split(',')[3:9])] for l in L])
for n in sys.argv[1:]:
    E=eph(n,'2010-01-01','2026-12-28');G=collections.defaultdict(list)
    for l in obs(n):
        if len(l)<80 or not l[65:70].strip(): continue
        try: y,m,d=l[15:32].split();t=2451544.5+(np.datetime64(f'{y}-{m}-{int(float(d)):02d}')-np.datetime64('2000-01-01')).astype(int)+float(d)%1;G[(l[77:80],l[70])].append((t,float(l[65:70])))
        except Exception: pass
    print(n)
    for k,v in sorted(G.items(),key=lambda z:-len(z[1])):
        v=np.array(v)
        if len(v)<40: continue
        t=v[:,0];r,_,D,_,ph,lon=[np.interp(t,E[:,0],E[:,j]) for j in range(1,7)] if E.shape[1]==7 else (None,)*6
        k2=(ph>3)&(t>E[0,0]);red=v[:,1]-5*np.log10(r*D)
        if k2.sum()<40 or np.ptp(r[k2])<.3: continue
        lr=np.log10(r[k2]);o=[]
        for tm in(0,1,2):
            try: c,e,s=fit(lr-lr.mean(),ph[k2],np.radians(lon[k2]),red[k2],tm);o.append(f'{2-c[2]:.2f}±{e[2]:.2f}')
            except Exception as x: o.append('-')
        print('  ',k,len(t),'app mag',np.percentile(v[:,1],[5,50,95]).round(1),'n:',o,'scatter',round(s,2),' slope',round(c[1],3))
