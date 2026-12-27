import json,collections,numpy as np
R={}
for f in('clslc.json','nlc.json','lablc.json'): R.update({k:v for k,v in json.load(open(f)).items() if v})
A=json.load(open('A.json'));C={}
for a in A:
    n=a['name'];t0=float((np.datetime64(a['date_in_register'])-np.datetime64('1858-11-17')).astype(int))
    if a['cause'].startswith(('asteroid','one ATLAS','one iPTF')): C[n]=(a['cause'],'');continue
    q=[q for o in R.get(n,{}).values() for q in o['det'] if t0-1<q[0]<t0+2]
    if not q: C[n]=('no ZTF alert found for that date','');continue
    pos=[x for x in q if x[4] in(1,'1','t')];rb=max((x[5] or 0) for x in q)
    C[n]=(('one stray point of light' if pos else 'a spot of missing light, not a new light'),round(rb,2))
json.dump(C,open('cause.json','w'));print(collections.Counter(v[0].split(' (')[0][:24] for k,v in C.items()));print([(k,v) for k,v in C.items()])
