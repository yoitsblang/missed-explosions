# independent check with JPL Horizons, seen from Palomar (I41)
import urllib.request,urllib.parse,json,numpy as np,re,random,time
import ana; from sel import good
S=json.load(open('ent_sec.json')); Zs=np.load('ent_sec.npz')['e']; T=json.load(open('two.json')); O=json.load(open('cand_real.json')); Q=[]
random.seed(4)
for r in random.sample([r for r in T if len(r[3])>1],9):
    seen=set()
    for i,n in enumerate(S):
        if n[0]!=r[0]: continue
        for row in r[5]:
            if row[3] and abs(row[1]-round(float(Zs[i,3]),2))<.011 and row[3][0][0] not in seen: seen.add(row[3][0][0]); Q.append((r[0],row[3][0][0],Zs[i,0],Zs[i,1],Zs[i,2],Zs[i,3]))
for x in O:
    if good(x) and (x['name'] in('SN 2023aeev','SN 2023aeej','SN 2023aefw','AT 2021aief','AT 2024vid') or x['rock'].startswith(('(136199)','(2060)'))): Q.append((x['name'],x['rock'],*ana.Z[x['n'],:4]))
res=[]
for n,rock,jd,ra,de,m in Q:
    num=re.match(r'\((\d+)\)',rock); c=(num.group(1)+';') if num else "DES="+rock+";"
    p=dict(format='json',COMMAND=f"'{c}'",OBJ_DATA='NO',MAKE_EPHEM='YES',EPHEM_TYPE='OBSERVER',CENTER="'I41@399'",TLIST=f"'{jd:.6f}'",TLIST_TYPE='JD',QUANTITIES="'1,9'",ANG_FORMAT='DEG',EXTRA_PREC='YES',CSV_FORMAT='YES')
    try:
        t=json.load(urllib.request.urlopen(urllib.request.Request('https://ssd.jpl.nasa.gov/api/horizons.api?'+urllib.parse.urlencode(p),headers={'User-Agent':'research script'}),timeout=40))['result']
        l=t.split('$$SOE')[1].split('$$EOE')[0].strip().split(','); f=[a.strip() for a in l]; v=[float(a) for a in f[1:] if re.match(r'^-?\d+\.\d+$',a)]; E=(ra-v[0])*3600*np.cos(np.radians(de)); N=(de-v[1])*3600; print(n,rock,f[0],'offset E %.2f N %.2f'%(E,N),'mag seen %.2f JPL %.2f'%(m,v[2]),flush=True); res.append((n,rock,E,N,m,v[2]))
    except Exception as e: print(n,rock,'ERR',e,(t if 't' in dir() else '')[-300:])
    time.sleep(.4)
json.dump(res,open('jpl.json','w'),default=float); s=[np.hypot(r[2],r[3]) for r in res]; print(len(s),'median',np.median(s),'max',max(s))
