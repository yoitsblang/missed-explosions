import json,re,collections
L={it['n']:it for it in json.load(open('blind.json'))}
M={}
for f in 'abc':
    for a,b in re.findall(r'(\d+):(\d)',open(f'marks_{f}.txt').read()): M[int(a)]=int(b)
assert sorted(M)==sorted(L),(len(M),len(L))
for q in (True,False,None):
    print('quiet' if q else 'busy' if q is False else 'all')
    for k in ('real','control','fake'):
        c=collections.Counter(M[n] for n,it in L.items() if it['kind']==k and (q is None or it['q']==q)); t=sum(c.values())
        print('  ',k,'n',t,'| 2:',c[2],'1:',c[1],'0:',c[0], '| share of 2: %.0f%%'%(100*c[2]/max(t,1)))
for lo,hi in ((.1,.125),(.125,.15),(.15,.2)):
    print(lo,hi,{k:dict(collections.Counter(M[n] for n,it in L.items() if it['kind']==k and lo<=it['b']<hi)) for k in ('real','control','fake')})
S=[dict(L[n],mark=M[n]) for n in L if L[n]['kind']=='real' and M[n]==2]
json.dump(S,open('sure.json','w')); print('sure real',len(S),'quasars',len({s['i'] for s in S}),'quiet',sum(s['q'] for s in S), 'max b',max(s['b'] for s in S))
