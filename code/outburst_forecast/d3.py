import json,numpy as np
D=json.load(open('bt3d.json'));R=json.load(open('ob2.json'));S=np.array([d[2] for d in D]);a,m,b,P,s,nc,age,T=[np.array([d[k] for d in D],float) for k in(3,4,5,6,7,8,9,1)]
last=np.array([max([e[0] for e in R[d[0]]['E'] if e[0]<d[1]]) for d in D]);ph=(T-last)/P
rng=np.random.default_rng(0)
def rep(k,n):
    if k.sum()<30: print(n,k.sum()); return
    ins=(S>=a)&(S<=b);# comparator: next start uniform in [T,T+P]: chance to fall inside [a,b]
    c=np.clip((np.minimum(b,T+P)-np.maximum(a,T))/P,0,1);mi=np.abs(S-m)/P;u=np.abs(T+rng.uniform(0,1,len(T))*P-(T+P/2))/P;f=S<1e8
    print(f'{n}: n {k.sum()} stars {len({D[i][0] for i in np.where(k)[0]})} inside {ins[k].mean():.2f} random phase {c[k].mean():.2f}; median miss {np.median(mi[k&f]):.3f} beats ({np.median(np.abs(S-m)[k&f]):.1f} d), clueless {np.median(u[k]):.2f}; width/P {np.mean(((b-a)/P)[k]):.2f}')
rep(np.ones(len(T),bool),'all')
for lo,hi in((0,.16),(.16,.2),(.2,.24),(.24,.29)): rep((s>=lo)&(s<hi),f's {lo}-{hi}')
for lo,hi in((0,.5),(.5,1),(1,1.5),(1.5,3),(3,50)): rep((ph>=lo)&(ph<hi),f'phase {lo}-{hi}')
for x in((.2,1.),(.24,1.),(.24,1.3)): rep((s<x[0])&(ph<x[1]),f's<{x[0]} phase<{x[1]}')
for q in(8,15,30): rep((ph<1.3)&(age<q),f'phase<1.3 age<{q}')
# observed share of bright nights that gave an alert
n=h=0
for r in R.values():
    nt=set(r['nt']);al=set(r['al'])
    for e in r['E']:
        if e[1]-e[0]>=3:
            z=[x for x in range(int(e[0])+1,int(e[1])) if x in nt]; n+=len(z);h+=sum(x in al for x in z)
print('nights inside an outburst with exposure',n,'with alert',round(h/n,3))
