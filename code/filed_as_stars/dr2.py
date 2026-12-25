# the ZTF team's own type Ia sample (DR2, 3,628 events, Rigault et al.) as an extra list: near(L,R)
import csv,math
P='F:/Clusters/nova/holes/dr2/snia_data.csv'; T=None
def table():
    global T
    if T is None:
        R=list(csv.DictReader(open(P,encoding='utf8'))); a=next(k for k in R[0] if k.lower() in('ra','ra_deg')); d=next(k for k in R[0] if k.lower() in('dec','dec_deg','decl')); T=[(float(r[a]),float(r[d]),r['ztfname'],r.get('t0','')) for r in R if r[a] and r[d]]
        n0=len(T)   # and the first release (Dhawan et al. 2022), which holds events that the second one dropped
        for l in open('F:/Clusters/nova/holes/dr2/dr1.txt',encoding='utf8'):
            c=l.strip().split(',')
            if len(c)>4 and c[0].startswith('ZTF'): T.append((float(c[2]),float(c[3]),c[0],'DR1 '+c[4]))
        assert len(T)-n0>700
    return T
def near(L,R=10):
    H={}
    for o,a,d in L:
        for x,y,n,t in table():
            if abs(y-d)*3600<R and abs((x-a+180)%360-180)*math.cos(math.radians(d))*3600<R: H.setdefault(o,[]).append((round(math.hypot((x-a)*math.cos(math.radians(d)),y-d)*3600,2),n,t))
    return H
if __name__=='__main__':
    import json; print(len(table()),'events'); N=json.load(open('F:/Clusters/nova/holes/hnames.json')); U={u['oid']:u for u in json.load(open('F:/Clusters/nova/holes/sel.json'))}
    print('published H',{N[o]:v for o,v in near([(o,U[o]['ra'],U[o]['dec']) for o in N],10).items()}); print('all selected holes',{o:v for o,v in near([(o,u['ra'],u['dec']) for o,u in U.items()],10).items()})
    O={o['id']:o for o in json.load(open('F:/Clusters/nova/holes/sr/pool.json'))}; C=json.load(open('F:/Clusters/nova/holes/sr/cand.json')); M=near([(i,O[i]['ra'],O[i]['dec']) for i in C],10); print('misfiled stars',len(C),'in the team list',len(M),[(C.index(i)+1,v) for i,v in M.items()])
    A=near([(i,o['ra'],o['dec']) for i,o in O.items()],3); print('whole pool matches',len(A),'of them not in the register',sum(not O[i]['K'] for i in A))
