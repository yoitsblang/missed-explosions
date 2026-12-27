# final cut: asteroid entries
import json,numpy as np,collections,datetime as dt
from ana import M,Z
O=json.load(open('cand_real.json'))
def good(x,cut=2.0):
    t=x['top']
    if not t: return False
    return np.hypot(t[0],t[1])<cut and abs(x['mag']-x['V']+.15)<1.2
if __name__=='__main__':
    G=[x for x in O if good(x)]; seen={}
    for x in G:
        s=np.hypot(*x['top'][:2])
        if x['n'] not in seen or s<np.hypot(*seen[x['n']]['top'][:2]): seen[x['n']]=x
    G=list(seen.values()); print(len(G))
    print('typed',[(x['name'],x['typ'],x['date'][:10],M[x['n']][7],x['inn'],x['rock'],round(x['mag']-x['V'],2),x['top'][:2]) for x in G if x['typ']])
    print('--- creation much later than discovery')
    for x in G:
        a=dt.date.fromisoformat(x['date'][:10]); b=dt.date.fromisoformat(M[x['n']][7]); x['lag']=(b-a).days
    print(np.histogram([x['lag'] for x in G],[-9,1,2,3,7,14,30,60,120,365,1000,5000]))
    for x in sorted(G,key=lambda x:-x['lag'])[:90]: print(x['name'],x['typ'] or '-',x['date'][:10],M[x['n']][7],x['lag'],x['src'],x['rep'],x['inn'],'|',x['rock'],round(x['mag']-x['V'],2),x['top'][:2])
    print('--- several surveys')
    for x in G:
        i=[a.strip() for a in x['inn'].split(',') if a.strip()]
        if len(set(a[:3] for a in i))>1: print(x['name'],x['typ'] or '-',x['date'][:10],M[x['n']][7],x['inn'],'|',x['rock'],round(x['mag']-x['V'],2),x['top'][:2])
