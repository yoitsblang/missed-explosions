# check 5: is a type for these already listed on the Rochester supernova pages (D. Bishop)? by name and by place
import re,json,math,collections,html
B='F:/Clusters/nova/cls/big/'; T=[t for t in json.load(open(B+'t3table.json')) if not t['not_used_because']]
def deg(r,d):
    a=[float(x) for x in r.split(':')]; b=[float(x) for x in d.replace('+','').split(':')]; s=-1 if d.strip().startswith('-') else 1
    return 15*(a[0]+a[1]/60+a[2]/3600), s*(abs(b[0])+b[1]/60+b[2]/3600)
rows=[]; bad=0
for l in open(B+'roch/sndateall.html',encoding='latin-1'):
    if not l.startswith('<tr><td>'): continue
    c=[re.sub('<.*?>','',x).strip() for x in l.split('</td>')]
    try: r,d=deg(c[0],c[1])
    except Exception: bad+=1; continue
    rows.append((r,d,c))
print(len(rows),'rows',bad,'bad')
g=collections.defaultdict(list)
for x in rows: g[(int(x[0]*20),int((x[1]+90)*20))].append(x)
out=[]
for t in T:
    n=re.sub(r'^\D+','',t['name']); best=[]
    for i in(-1,0,1):
        for j in(-1,0,1):
            for r,d,c in g[(int(t['ra']*20)+i,int((t['dec']+90)*20)+j)]:
                s=math.hypot((r-t['ra'])*math.cos(math.radians(d)),d-t['dec'])*3600
                if s<4: best.append((round(s,1),c[7],c[9],c[10],c[11] if len(c)>11 else '',c[6]))
    out.append(dict(name=t['name'],ours=t['type'],lead=t['lead'],G=t['G'],z=t['redshift_from_supernova'],else_=t['type_named_elsewhere'],roch=best))
json.dump(out,open(B+'roch.json','w'))
print('found on the list',sum(bool(o['roch']) for o in out)); ty=[(o['name'],o['ours'],o['lead'],o['G'],o['z'],o['else_'],sorted({b[1] for b in o['roch']})) for o in out]
print(collections.Counter(tuple(x[6]) for x in ty).most_common(20))
for x in ty:
    if x[6] and not all(k.lower() in('unk','','n/a') for k in x[6]): print(x)
