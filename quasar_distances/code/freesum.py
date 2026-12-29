import json,glob,numpy as np,re
R={r['id']:r for f in glob.glob('free_*.json') for r in json.load(open(f))}; BADP={'za308'}; l=lambda a,b:abs(np.log((1+a)/(1+b))); N={j['id']:j for f in('list.json','list2.json','listc.json','listr.json') for j in json.load(open(f))}
C=[r for r in R.values() if r['set'] in 'AC' and not(N[r['id']]['name'] in('HS 0929+3156','QBQS J0257-3126'))]; w=sorted(C,key=lambda r:-r['W'])[:10]; print(len(C),'controls, highest W_free',[(N[r['id']]['name'],r['set'],r['z'],round(r['zf'],3),round(r['W'],1),r['ha'] and round(r['ha'],1)) for r in w])
C=[r for r in C if 'QBQS J025716' not in N[r['id']]['name']]; X=max(27.4,1.25*max(r['W'] for r in C)); print('threshold',round(X,1),'controls passing with Ha>=5:',sum(r['W']>X and (r['ha'] or 0)>=5 for r in C))
F=json.load(open('final.json')); K={r['id']:(k,r) for k in F for r in F[k]}
S=[r for r in R.values() if r['set'] in('B','B2')]; P=[r for r in S if r['W']>X and (r['ha'] or 0)>=5]; import collections; print('suspects',len(S),'free search passes',len(P),collections.Counter(K[r['id']][0] for r in P if r['id'] in K))
def spec(r): q=K[r['id']][1]; return [v for v in(q.get('sdss20'),q.get('desi')) if v]
T=[(r,spec(r)) for r in P if r['id'] in K and spec(r)]; print('of these with Sloan or DESI spectrum',len(T),'agree',sum(any(l(v,r['zf'])<.03 for v in s) for r,s in T),[(N[r['id']]['name'],r['z'],round(r['zf'],3),s,round(r['W'])) for r,s in T if not any(l(v,r['zf'])<.03 for v in s)])
print('free passes but race said right:'); [print('  ',r['id'],N[r['id']]['name'],r['z'],round(r['zf'],3),round(r['W']),round(r['ha'],1),spec(r)) for r in P if K.get(r['id'],('',))[0]=='right']
print('NEW from the open ones:'); [print('  ',r['id'],N[r['id']]['name'],r['z'],'->',round(r['zf'],3),'W',round(r['W']),'Ha',round(r['ha'],1),'lead',round(r['f']-r['second']),'rough',round(N[r['id']]['zq'],2),spec(r)) for r in P if K.get(r['id'],('',))[0]=='open']
W=[(r,K[r['id']][1]) for r in S if K.get(r['id'],('',))[0]=='wrong']; d=[(l(r['zf'],q['mine']),r,q) for r,q in W]; print('wrong ones: free value within 0.01 of race value',sum(a<.01 for a,_,_ in d),'0.01-0.03',sum(.01<=a<.03 for a,_,_ in d),'else',sum(a>=.03 for a,_,_ in d)); 
for a,r,q in sorted(d,key=lambda t:-t[0]):
    if a>=.012: print('  ',r['id'],q['name'],q['zp'],'race',round(q['mine'],3),round(q['a']),'free',round(r['zf'],3),round(r['f']),'Ha',r['ha'] and round(r['ha'],1),'spec',spec(r),[x[0] for x in q['ned']])
