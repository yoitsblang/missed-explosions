import json,math
c=json.load(open('gral/cam_rows.json')); sep=lambda a,b:math.hypot((a[0]-b[0])*math.cos(math.radians(b[1])),a[1]-b[1])*3600
used=[]; 
for v in json.load(open('tpl/nozl.json')).values(): used.append((v[0],v[1]))
names=' '.join(open('tpl/f1.txt').read().split()); cast='J0158 HE0047 HE0435 HS0818 J0818 J0903 J1131 J1155 J1226 J1332 J1353 J1406 J1030 J1654 J0142 B1030 MG1654 Q0142'.split()
A=[];B=[];ex=0
def num(s):
    try: return float(s)
    except: return None
for q in c:
    n=q[0]; zs=num(q[3]); zl=num(q[4]); s=num(q[5]) or 0
    short=n.replace('SDSS','').replace('PS','').replace('DES','')
    if any(sep((q[1],q[2]),u)<10 for u in used) or any(k in n for k in cast) or any(short[-9:]==w or w in n for w in names.split() if w.startswith('J')): ex+=1; continue
    if zs is None or s>4: continue
    if zl is not None and zl>=.1 and zs-zl>=.15: A.append((n,q[1],q[2],zs,zl,s,q[7]))
    elif zl is None: B.append((n,q[1],q[2],zs,q[4],s,q[7]))
print('excluded as used',ex,'test',len(A),'targets',len(B)); 
for b in B: print(b)
json.dump(dict(A=A,B=B),open('tpl/t6.json','w'))
