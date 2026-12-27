import urllib.request,urllib.parse,json,re,time
def hz(cmd,start,stop,step):
    p=dict(format='json',COMMAND=f"'{cmd}'",OBJ_DATA='NO',MAKE_EPHEM='YES',EPHEM_TYPE='OBSERVER',CENTER="'I41@399'",START_TIME=f"'{start}'",STOP_TIME=f"'{stop}'",STEP_SIZE=f"'{step}'",QUANTITIES="'1'",ANG_FORMAT='DEG',EXTRA_PREC='YES',CSV_FORMAT='YES',CAL_FORMAT='JD')
    t=json.load(urllib.request.urlopen(urllib.request.Request('https://ssd.jpl.nasa.gov/api/horizons.api?'+urllib.parse.urlencode(p),headers={'User-Agent':'research script'}),timeout=60))['result']; o=[]
    for l in t.split('$$SOE')[1].split('$$EOE')[0].strip().splitlines():
        f=[a.strip() for a in l.split(',')]; v=[a for a in f[1:] if re.match(r'^-?\d+\.\d+$',a)]; o.append((float(f[0]),float(v[0]),float(v[1])))
    return o
P={'eris':hz('136199;','2018-08-15','2019-01-10','1d')}
for k,c,a,b in(('fitz','4985;','2026-08-06 12:00','2026-08-08 12:00'),('sc61','79693;','2026-08-07 12:00','2026-08-09 12:00')): time.sleep(1); P[k]=hz(c,a,b,'30m')
json.dump(P,open('paths.json','w')); print({k:len(v) for k,v in P.items()})
