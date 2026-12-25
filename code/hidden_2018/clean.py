# clean holes: one master picture with >=10 detections, >=97 % negative, >1 year, and what the other masters say.  clean.table() -> {oid:{...}}
import json,host,known,collections,math
P='F:/Clusters/nova/holes/'
def gb(a,d):
    D=math.pi/180; return math.degrees(math.asin(math.sin(d*D)*math.sin(27.12825*D)+math.cos(d*D)*math.cos(27.12825*D)*math.cos((a-192.85948)*D)))
def table():
    D=json.load(open(P+'det.json')); J=json.load(open(P+'host.json')); W={}
    for o,x in D.items():
        g=collections.defaultdict(lambda:[0,0,0,9e9,0,0,0,0])   # rfid -> n, nneg, sum mag, first,last, ra,dec, dn
        for rf,fid,s,n,m,a,b,ra,de,dn in x['d']:
            q=g[rf]; q[0]+=n; q[1]+=n*(s==-1); q[2]+=n*(m or 0); q[3]=min(q[3],a); q[4]=max(q[4],b); q[5]+=n*ra; q[6]+=n*de; q[7]+=n*(dn or 0)
        A=sum(q[0] for q in g.values()); N=sum(q[1] for q in g.values()); H=[]
        for rf,q in g.items():
            if q[0]>=10 and q[1]>=.97*q[0] and q[4]-q[3]>365: r=x['r'].get(rf,[None]*5); H.append(dict(rf=rf,n=q[0],mag=round(q[2]/q[0],2),span=round((q[4]-q[3])/365.25,1),dn=round(q[7]/q[0],2),start=r[1],end=r[2],nf=r[3],field=r[0],magnr=r[4]))
        a=sum(q[5] for q in g.values())/A; d=sum(q[6] for q in g.values())/A; h=max(J[o],key=lambda z:z[-1])
        W[o]=dict(ra=a,dec=d,n=A,neg=N/A,H=sorted(H,key=lambda h:-h['n']),first=min(q[3] for q in g.values()),last=max(q[4] for q in g.values()),b=gb(a,d),sg=h[0],gd=h[1],gr=h[2],host=h)
    return W
if __name__=='__main__':
    W=table(); C={o:w for o,w in W.items() if w['H'] and w['neg']>=.97}; print('looked at',len(W),'clean',len(C)); K=known.best([(o,w['ra'],w['dec']) for o,w in W.items()],3)
    win=lambda o:any('2017-08'<=h[4][:7]<='2018-12' for h in K.get(o,[]))
    def row(l,S): S=list(S); print(f'{l:34s} {len(S):4d} in lists, 2017.6-2018.9: {sum(map(win,S)):4d}  other date {sum(o in K and not win(o) for o in S)}')
    row('all',W); row('clean',C); row('not clean',set(W)-set(C))
    for lo,hi in((0,10),(10,20),(20,90)): row(f'clean |b| {lo}-{hi}',[o for o in C if lo<=abs(C[o]['b'])<hi])
    X=[o for o in C if abs(C[o]['b'])>=15]
    for lo,hi in((0,58120),(58120,58180),(58180,58240),(58240,58330),(58330,58480),(58480,99999)): row(f'|b|>15 master ends {lo}-{hi}',[o for o in X if lo<=(C[o]['H'][0]['end'] or 0)<hi])
    for lo,hi in((14,17),(17,18.5),(18.5,19.5),(19.5,20.2),(20.2,21.5)): row(f'|b|>15 depth {lo}-{hi}',[o for o in X if lo<=C[o]['H'][0]['mag']<hi])
    for lo,hi in((10,16),(16,18),(18,19),(19,20),(20,21),(21,25)): row(f'|b|>15 galaxy r {lo}-{hi}',[o for o in X if lo<=(C[o]['gr'] or 24)<hi])
    for lo,hi in((0,.05),(.05,.15),(.15,.3)): row(f'|b|>15 star score {lo}-{hi}',[o for o in X if lo<=C[o]['sg']<hi])
