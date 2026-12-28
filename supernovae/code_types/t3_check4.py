# THIRD CHECK of T3 (written before run3 was done): types claimed anywhere else for the same event. Sources: Open Supernova Catalog, Gaia Science Alerts page, ZTF Bright Transient Survey, the register's newest files
import json,csv,sys,math,collections,importlib.util as iu
B='F:/Clusters/nova/cls/big/'; P=[o for o in json.load(open(B+'run3.json')) if o['ok']]
s=iu.spec_from_file_location('osc','F:/Clusters/nova/sn/osc.py'); m=iu.module_from_spec(s); s.loader.exec_module(m); S=[]
S+=[('OSC',a,d,n,t,dt) for a,d,n,t,dt,_,_ in m.rows() if t]
for r in csv.DictReader(open('F:/Clusters/nova/unrep/gsa.csv',encoding='utf8',errors='replace')):
    r={k.strip():(v or '').strip() for k,v in r.items() if k}
    if r.get('Class') and r['Class'].lower()!='unknown': S.append(('GSA',float(r['RaDeg']),float(r['DecDeg']),r['#Name'],r['Class'],r['Date']))
for r in csv.DictReader(open('F:/Clusters/nova/unrep/bts.csv',encoding='utf8')):
    if r.get('type') and r['type']!='-':
        h=[float(x) for x in r['RA'].split(':')]; g=[float(x) for x in r['Dec'].strip('+-').split(':')]; S.append(('BTS',15*(h[0]+h[1]/60+h[2]/3600),(-1 if r['Dec'][0]=='-' else 1)*(g[0]+g[1]/60+g[2]/3600),r['ZTFID'],r['type'],r['peakt']))
sys.path.insert(0,'F:/Clusters/nova/unrep/rep/now'); import pfx
def fam(t):
    t=t.replace('SN','').replace('SLSN','SL').replace('?','').strip()
    if t.startswith(('Ia','I-pec')) : return 'Ia'
    if t.startswith('IIb'): return 'IIb'
    if t.startswith(('Ib','Ic')): return 'Ibc'
    if t.startswith(('II','SL-II')): return 'II'
    return 'other:'+t
O=[]
for o in P:
    a,d=float(o['ra']),float(o['dec']); c=math.cos(math.radians(d))
    for src,x,y,n,t,dt in S:
        if abs(y-d)<.001 and math.hypot(((x-a+180)%360-180)*c,y-d)*3600<3: O.append((o['name'],o['type'],src,n,t,fam(t),str(dt)[:10],o['date']))
    if o['name'] in pfx.sn: O.append((o['name'],o['type'],'register',o['name'],pfx.sn[o['name']][0],fam(pfx.sn[o['name']][0]),'',o['date']))
sn=[x for x in O if not x[5].startswith('other')]; ok=lambda x: x[1]==x[5] or (x[5]=='IIb' and x[1] in('II','Ibc'))
E={}
for x in sn: E.setdefault(x[0],[]).append(x)
k=sum(any(ok(x) for x in v) and all(ok(x) for x in v) for v in E.values()); print('answers',len(P),'events with a supernova type claimed elsewhere',len(E),'same family',k,'= %.1f%%'%(100*k/max(len(E),1)))
print('NOT the same',[v for v in E.values() if not all(ok(x) for x in v)]); print('other claims',[x for x in O if x[5].startswith('other')]); json.dump(O,open(B+'check4.json','w'))
