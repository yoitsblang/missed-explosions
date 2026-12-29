import pickle,datetime as dt,numpy as np,collections,re
D=pickle.load(open('DATA/tns.pkl','rb')); o0=dt.date(2016,1,1).toordinal(); R=[]
bad=0
for r in D:
    try: d=dt.date.fromisoformat(r[5][:10]).toordinal(); rep=dt.date.fromisoformat(r[10][:10]).toordinal(); m=float(r[6])
    except Exception: bad+=1; continue
    R.append((d,rep,m,r[3]!='' ,r[3],r[8]))
print(len(D),'unreadable',bad); d=np.array([r[0] for r in R]); rep=np.array([r[1] for r in R]); m=np.array([r[2] for r in R]); t=np.array([r[3] for r in R])
ok=(d>=o0)&(d<=dt.date(2026,10,31).toordinal())&(m<=19)&(m>8)&(rep-d<=30)&(rep-d>=-1); d,m,t=d[ok],m[ok],t[ok]; G=[r[5] for r,k in zip(R,ok) if k]; print('sample',len(d),'typed',t.mean())
np.savez('DATA/s.npz',d=d,m=m,t=t); print(collections.Counter(G).most_common(12))
for y in range(2016,2027): k=(d>=dt.date(y,1,1).toordinal())&(d<=dt.date(y,12,31).toordinal()); print(y,k.sum(),round(t[k].mean(),3))
def ratio(off,wins=range(2016,2026),L=18):
    O=E=0; per=[]
    for y in wins:
        a=dt.date(y,10,1).toordinal(); b=dt.date(y+1,2,28).toordinal(); s=dt.date(y,12,15).toordinal()+off
        k=(d>=a)&(d<=b); w=k&(d>=s)&(d<s+L); c=k&~w; O+=t[w].sum(); e=w.sum()*t[c].mean(); E+=e; per.append((t[w].sum(),e,w.sum()))
    return O/E,O,E,per
q,O,E,per=ratio(0); print('CHRISTMAS ratio',round(q,3),O,round(E,1)); print([(2016+i,int(a),round(b,1),int(c),round(a/b,2)) for i,(a,b,c) in enumerate(per)])
off=[k for k in range(-75,60) if abs(k)>=18]; F=np.array([ratio(k)[0] for k in off]); print('moved windows: min',F.min().round(3),'at',off[int(F.argmin())],'max',F.max().round(3),'share below Christmas',(F<=q).mean())
rng=np.random.default_rng(1); P=np.array([(a,b) for a,b,c in per]); B=[(lambda i:P[i,0].sum()/P[i,1].sum())(rng.integers(0,10,10)) for _ in range(5000)]; print('bootstrap',np.percentile(B,[2.5,5,50,95,97.5]).round(3))
