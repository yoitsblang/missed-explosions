import json,random,numpy as np
J=json.load(open('join.json')); random.seed(20261228)
for j in J:
    from math import sin,cos,radians,asin,degrees
    a,d=radians(j['ra']),radians(j['dec']); j['b']=degrees(asin(sin(d)*sin(radians(27.12825))+cos(d)*cos(radians(27.12825))*cos(a-radians(192.85948))))
B=[j for j in J if j['z']>=.25 and abs(j['b'])>12 and len(j['zs'].split('.')[-1])>=3 and j['type'][0] in 'QA' and j['rz']!='GAIA3']
# A: random bright quasars, even in log(1+z); B: strong clash
A=[]; E=np.linspace(np.log(1.25),np.log(5.6),501); L=np.array([np.log(1+j['z']) for j in B]); used=set()
for lo,hi in zip(E,E[1:]):
    I=[i for i in np.where((L>=lo)&(L<hi))[0] if i not in used]; b=sorted(I,key=lambda i:B[i]['G']); b=[i for i in b if B[i]['G']<17.3] or b[:3]
    if b: i=random.choice(b); used.add(i); A.append({**B[i],'set':'A'})
C=[{**j,'set':'B'} for i,j in enumerate(B) if i not in used and abs(j['dl'])>.15 and abs(j['dl'])>4*j['ez']/(1+j['zq'])]
S=A+C; random.shuffle(S); [j.update(id='za%03d'%k) for k,j in enumerate(S)]; json.dump(S,open('list.json','w')); print(len(B),'random',len(A),'clash',len(C),'G of A',np.percentile([j['G'] for j in A],[5,50,95]),'z',A[0]['z'],A[-1]['z'],'G of B',np.percentile([j['G'] for j in C],[5,50,95]))
