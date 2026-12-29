import json,math; from load import *
S=json.load(open('sparcl.json')); P=json.load(open('spall.json')); E=json.load(open('evid.json')); I=json.load(open('ir.json')); lr=lambda a,b:abs(math.log((1+a)/(1+b)))
L=sorted([t for t in T if fl(t['beta-max'])],key=lambda t:-fl(t['beta-max'])); C={}
print(list(E.items())[:2])
for k,t in enumerate(L,1):
    z=fl(t['z']); i=t['ID']
    if z is None: C[i]='no z'; continue
    a=[x['data_release'] for x in S.get(i) or [] if x['spectype']!='STAR' and lr(x['redshift'],z)<.01]; b=[x for x in P.get(i,[]) if x[0]!='STAR' and lr(x[1],z)<.01]; C[i]='spec' if a or b else '?'
top=[t for t in L if fl(t['beta-max'])>=15]; from collections import Counter
print(len(L),Counter(C.values()),len(top),Counter(C[t['ID']] for t in top)); json.dump(C,open('count.json','w'))
print('OPEN TOP:'); 
for t in top:
    if C[t['ID']]!='spec': print(t['ID'],t['OName'],t['beta-max'],t['z'],'IR',I.get(t['ID']),'E',str(E.get(t['ID']))[:160])
