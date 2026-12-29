# faint control group C: same sources and brightness as B2, published and rough value agree
import json,random,collections,sys,numpy as np; from math import sin,cos,radians,asin,degrees
U={(round(j['ra'],3),round(j['dec'],3)) for f in('list.json','list2.json','listr.json') for j in json.load(open(f))}; src=set(j['rz'] for j in json.load(open('list2.json')))
Q=json.load(open('quaia2.json')); M=json.load(open('mq2.json')); print(Q['H'],M['H'],len(Q['R']),len(M['R']))
q=[dict(zip(Q['H'],r)) for r in Q['R']]; m=[dict(zip(M['H'],r)) for r in M['R']]
k=lambda a,d:(round(float(a)*200),round(float(d)*200)); G=collections.defaultdict(list)
for o in q: G[k(o['RA_ICRS'],o['DE_ICRS'])].append(o)
C=[]
for o in m:
    if o['rz'] not in src or not o['z'] or not o['Type'] or o['Type'][0] not in 'QA' or float(o['z'])<.25: continue
    ra,de=(o['RAJ2000'],o['DEJ2000']); 
    try: ra,de=float(ra),float(de)
    except ValueError: h=[float(v) for v in ra.split()]; d=de.split(); ra=15*(h[0]+h[1]/60+h[2]/3600); de=(-1 if d[0][0]=='-' else 1)*(abs(float(d[0]))+float(d[1])/60+float(d[2])/3600)
    x,y=k(ra,de)
    for g in [g for a in(-1,0,1) for b in(-1,0,1) for g in G.get((x+a,y+b),[])]:
        if abs(float(g['DE_ICRS'])-de)*3600<2 and abs(float(g['RA_ICRS'])-ra)*cos(radians(de))*3600<2 and abs(np.log((1+float(g['zQuaia']))/(1+float(o['z']))))<.05 and (round(float(g['RA_ICRS']),3),round(float(g['DE_ICRS']),3)) not in U:
            a,d=radians(ra),radians(de); b=degrees(asin(sin(d)*sin(radians(27.12825))+cos(d)*cos(radians(27.12825))*cos(a-radians(192.85948))))
            if abs(b)>12: C.append(dict(ra=float(g['RA_ICRS']),dec=float(g['DE_ICRS']),name=o['Name'],z=float(o['z']),rz=o['rz'],zq=float(g['zQuaia']),G=float(g['Gmag']),set='C'))
print('healthy faint ones',len(C),collections.Counter(c['rz'] for c in C).most_common(8)); random.seed(7); C=random.sample(C,120)
for i,c in enumerate(C): c['id']='zc%03d'%i
json.dump(C,open('listc.json','w')); open('idsc.txt','w',newline='\n').write(''.join(f"{c['id']} {c['ra']} {c['dec']}\n" for c in C)); print('G',np.percentile([c['G'] for c in C],[5,50,95]),collections.Counter(c['rz'] for c in C).most_common(8))
