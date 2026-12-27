# register entries that hold two separate explosions (B): episodes from ZTF, all labelled entries
import json,numpy as np
R={}
for f in('clslc.json','nlc.json','lablc.json'): R.update({k:v for k,v in json.load(open(f)).items() if v})
L={x['n']:x for x in json.load(open('lab.json'))}
mjd=lambda s:(np.datetime64(s[:10])-np.datetime64('1858-11-17')).astype(int)
day=lambda m:str(np.datetime64('1858-11-17')+np.timedelta64(int(m),'D'))
O=[]
for n,x in L.items():
    o=R.get(n)
    if not o: continue
    P=sorted((q[0],q[1],q[2],q[7],q[8],i,q[9],q[4] in(1,'1','t')) for i,l in o.items() for q in l['det'])
    D=[p for p in P if p[7]]; neg=len(P)-len(D)
    if len(D)<4: continue
    ep=[[D[0]]]
    for d in D[1:]:
        if d[0]-ep[-1][-1][0]>75: ep.append([d])
        else: ep[-1].append(d)
    E=[dict(a=e[0][0],b=e[-1][0],n=len(e),nn=len({int(d[0]) for d in e}),m=min(d[2] for d in e),ra=float(np.median([d[3] for d in e])),de=float(np.median([d[4] for d in e])),core=float(np.median([d[6] if d[6] is not None else 99 for d in e])),ob=sorted({d[5] for d in e})) for e in ep]
    S=[e for e in E if e['nn']>=4]
    rec=mjd(x['rec'] or x['disc']); dis=mjd(x['disc'])
    O.append(dict(n=n,t=x['t'],z=x['z'],rec=x['rec'],disc=x['disc'],grp=x['grp'],int=x['int'],neg=neg,nd=len(D),E=E,strong=len(S),rm=int(rec),dm=int(dis),cls=x['cls']))
json.dump(O,open('two2.json','w'))
def show(x):
    print('==',x['n'],x['t'] or '-','z',x['z'],'filed',x['rec'],'disc',x['disc'],x['grp'],'|',x['int'][:70],'| neg',x['neg'],'pos',x['nd'],x['cls'][:3])
    r=x['E'][-1]
    for e in x['E']: print(f"    {day(e['a'])} +{e['b']-e['a']:.0f}d n{e['n']}/{e['nn']} best {e['m']:.1f} pos({(e['ra']-r['ra'])*3600*np.cos(np.radians(r['de'])):+.2f},{(e['de']-r['de'])*3600:+.2f}) core {e['core']:.1f}")
B=[x for x in O if x['neg']<=.1*x['nd'] and len(x['E'])<=4 and 2<=x['strong']<=3]
def near(x,m,w=60): return [e for e in x['E'] if e['nn']>=4 and e['a']-w<m<e['b']+w]
B1=[x for x in B if near(x,x['rm'])]
print(len(O),'two strong episodes',len(B),'one of them at filing',len(B1),'typed',sum(bool(x['t']) for x in B1))
for x in sorted(B1,key=lambda x:(not x['t'],x['n'])): show(x)
