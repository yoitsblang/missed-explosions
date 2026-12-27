# every star that is public or about to be: asked again in VSX, Kostov 2025 (2 tables), Chen 2020, Gaia EB list, TIC. A server fault is repeated, never taken for "not listed".
# control: Gaia DR3 must return a star at the same place in the same round, or the round does not count
import json,os,csv,time,sys
from viz import viz,VizFault
D='../../';Q={}
for f in ('calculated_eclipses/stars.csv','second_witness/second_witness.csv'):
    for r in csv.DictReader(open(D+f,encoding='utf8')): Q.setdefault(r['gaia_dr4'],(float(r['ra']),float(r['dec']),f.split('/')[0]))
import numpy as np
z=np.load('orb.npz');ix={int(i):n for n,i in enumerate(z['id'])}
for i in list(json.load(open('e4/final.json')))+[str(s['id']) for s in json.load(open('e4/q1.json'))]+[str(s['id']) for s in json.load(open('e4/fin_all.json'))]:
    i=i.split('_')[0];k=ix[int(i)];Q.setdefault(i,(float(z['ra'][k]),float(z['dec'][k]),'new'))
CAT=(('gdr3','I/355/gaiadr3',3,'Source,Gmag,BP-RP,Teff,logg,Plx,RUWE'),('tic','IV/39/tic82',5,'TIC,GAIA,Tmag,Teff,Rad,Mass'),('vsx','B/vsx/vsx',20,'Name,Type,Period'),('kostov2','J/ApJS/279/50/table2',10,'TIC,Tmag'),('kostov3','J/ApJS/279/50/table3',10,'TIC,Per'),('chen','J/ApJS/249/18/table2',5,'ID,Per,Type'),('gaiaeb','I/358/veb',3,'Source,Freq'))
O=json.load(open('recheck.json')) if os.path.exists('recheck.json') else {};L=sorted(Q,key=lambda i:Q[i][2]!='new');print(len(L),'stars',flush=True);bad=0
while True:
    todo=[(i,c) for i in L for c in CAT if c[0] not in O.get(i,{})]
    if not todo: break
    for i,(n,s,rs,o) in todo:
        ra,de,w=Q[i]
        try: v=viz(s,ra,de,rs,o,tries=3,wait=4)
        except VizFault: bad+=1;time.sleep(min(60,5*bad));continue
        bad=0;O.setdefault(i,{'where':w})[n]=v;json.dump(O,open('recheck.json','w'));time.sleep(.6)
        if v and n not in('gdr3','tic'): print(i,w,n,v[:2],flush=True)
    print(time.strftime('%H:%M'),'left',sum(c[0] not in O.get(i,{}) for i in L for c in CAT),'of',len(L)*len(CAT),flush=True)
print('no Gaia DR3 star at the place (control):',[i for i in L if not O[i]['gdr3']]);print('END')
