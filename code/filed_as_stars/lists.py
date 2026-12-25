# ONE check against every list: check([(id,ra,dec)],R) -> {id:[text,...]}   (register + Open SN Catalog, Catalina/CBAT/MASTER/SNAD/ZTF bright, ZTF team Ia samples 1+2, ZTF names in SIMBAD, my own Gaia list)
import csv,math,glob,known,other,dr2,own,numpy as np
SZ=None
def simz(L,R):
    global SZ
    if SZ is None:
        SZ={}
        for f in('sr/simbad_ztf18.csv','sr/simbad_ztf19.csv'):
            for r in csv.DictReader(open('F:/Clusters/nova/holes/'+f,encoding='utf8')):
                if r['ra'] and r['dec']: SZ[r['id']]=(float(r['ra']),float(r['dec']),r['id'],r['otype'])
        SZ=list(SZ.values()); assert len(SZ)>4000
    H={}
    for o,a,d in L:
        for x,y,n,t in SZ:
            if abs(y-d)*3600<R and abs((x-a+180)%360-180)*math.cos(math.radians(d))*3600<R and not n.startswith('ZTF J'): H.setdefault(o,[]).append((round(math.hypot((x-a)*math.cos(math.radians(d)),y-d)*3600,2),n,t))
    return H
def check(L,R=10,lo='2017-03',hi='2019-12'):
    A=known.best(L,R); B=other.near(L,R); C=dr2.near(L,R); D=simz(L,3); E=own.near(L,3); H={}; S={}
    for o,_,_ in L:
        t=[]
        for x in A.get(o,[]): (t if x[0]<1.5 or not x[4] or lo<=x[4][:7]<=hi else S.setdefault(o,[])).append(' '.join(map(str,x)))
        t+=['other list: '+' '.join(map(str,x)) for x in B.get(o,[])]+['ZTF team Ia: '+' '.join(map(str,x)) for x in C.get(o,[])]+['paper/SIMBAD: '+' '.join(map(str,x)) for x in D.get(o,[])]+['mine: '+' '.join(map(str,x)) for x in E.get(o,[])]
        if t: H[o]=t
    return H,S
if __name__=='__main__':
    import json
    P='F:/Clusters/nova/holes/'; O={o['id']:o for o in json.load(open(P+'sr/pool.json'))}; C=json.load(open(P+'sr/cand.json')); H,S=check([(i,O[i]['ra'],O[i]['dec']) for i in C]); print('misfiled',len(C),{C.index(i)+1:v for i,v in H.items()},'siblings',{C.index(i)+1:v for i,v in S.items()})
    N=json.load(open(P+'hnames.json')); U={u['oid']:u for u in json.load(open(P+'sel.json'))}; H,S=check([(o,U[o]['ra'],U[o]['dec']) for o in U]); print('PUBLISHED',{N[o]:v for o,v in H.items() if o in N}); print('selected',{o:v for o,v in H.items() if o not in N}); print('siblings',S)
