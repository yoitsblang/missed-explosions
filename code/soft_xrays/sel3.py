# short ZTF flashes of 2019-06..2022 at very soft X-ray sources -> list
import json,sys,datetime as D; sys.path.insert(0,'../../holes'); import known
f=lambda m:(D.date(1858,11,17)+D.timedelta(days=int(m))).isoformat()
S={r['n']:r for r in json.load(open('xsoft.json'))}; A=json.load(open('alz2.json')); C=json.load(open('cp3.json')); P={r['n']:r for r in json.load(open('pre.json'))}; O=[]
for n,L in A.items():
    for i in L:
        if i[4]<max(4,3*S[n]['err']) and i[3]-i[2]<500 and f(i[2])>'2019-05' and f(i[2])<'2022-12' and i[1]>=2: O.append((n,i))
K=known.best([(i[0],i[7],i[8]) for n,i in O],10); print(len(A),'asked;',len(O),'short flashes')
for n,i in sorted(O,key=lambda x:x[1][2]):
    r=S[n]; c=(C.get(n) or [{}])[0]; p=P.get(n,{}); print(n.split('J')[1],'%.0f(%.0f)'%(r['c3'],r['c1']),r['b'],i[0],i[1],f(i[2]),f(i[3]),'sep %.1f±%.1f'%(i[4],r['err']),'g-r %.2f'%i[5] if i[5] is not None else '',c.get('LS10type'),'r',c.get('r0mag','')[:5],'W',c.get('W1-W2','')[:5],'gal',c.get('ClGalExgal'),c.get('SimbadName','')[:20],'TNS',K.get(i[0]),'LIT' if p.get('extra') or p.get('paper') else '')
