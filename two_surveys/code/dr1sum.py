import json,itertools,collections,csv
O=json.load(open('dr1all.json')); C=collections.Counter(); X=[]
def far(a,b): return (1+max(a,b))/(1+min(a,b))-1>.01
for q,R in O.items():
    R=[x for x in R if not x.get('redshift_warning') and x.get('spectype')=='QSO']; C['positions']+=1
    P=[(a,b) for a,b in itertools.combinations(R,2) if far(a['redshift'],b['redshift'])]
    if not P: C['no clean disagreeing pair']+=1; X.append((q,len(R))); continue
    C['disagree']+=1
    a,b=P[0]
    C['same exptime' if any(abs(a['exptime']-b['exptime'])<.01 for a,b in P) else 'different exptime']+=1
    pp=[(a,b) for a,b in P if a['specprimary'] and b['specprimary']]
    if pp:
        C['two primaries disagree']+=1; same=[(a,b) for a,b in pp if a['survey']==b['survey'] and a['program']==b['program']]
        C['  same phase+program' if same else '  other phase or program']+=1
        a,b=(same or pp)[0]; C['  '+' + '.join(sorted({a['survey']+'/'+a['program'],b['survey']+'/'+b['program']}))]+=1
    else: C['one or no primary among pair']+=1
    for x,y in P: C['pair '+' + '.join(sorted([x['survey']+'/'+x['program'],y['survey']+'/'+y['program']]))]+=1
for k,v in C.items(): print(v,k)
print(X[:10])
