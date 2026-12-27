import json,os,time;import lc
d=json.load(open('e3.json'));N=0;t=time.time();S=[]
for i,p in d['P'].items():
    x=d['O'].get(i)
    if not x: continue
    ra,de,G=float(x[0]['ra']),float(x[0]['dec']),float(x[0]['phot_g_mean_mag'])
    if de<=-28 or not 12.5<=G<=18 or p['d']<.03: continue
    S.append(i)
    if os.path.exists(f'lce3/{i}.json'): continue
    if os.path.exists(f'lc/{i}.json'): open(f'lce3/{i}.json','w').write(open(f'lc/{i}.json').read());continue
    r=lc.get('../lce3/'+i,ra,de)
    N+=r is not None
json.dump(S,open('e3pick.json','w'));print(len(S),'in the sample; fetched',N,round(time.time()-t),'s','groups',[sum(d['P'][i]['g']==g for i in S) for g in(1,2)])
