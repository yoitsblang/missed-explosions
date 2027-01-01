import numpy as np,itertools,collections as C
M=dict(np.load('mq.npz'));F=np.load('final.npz');T=np.load('settled.npz');z=M['z'];g=F['good'];new=T['new'].copy();i=[k for k in range(len(z)) if M['name'][k]=='2MASSi J1639179+390500'][0];new[i]=.9506
L={'Lya':1215.7,'CIV':1549,'CIII]':1909,'MgII':2799};a=z[g];b=new[g];P=list(itertools.permutations(L,2))
def who(a,b):
    d=np.array([np.abs((1+a)*L[y]/L[x]-(1+b))/(1+b) for x,y in P]);k=d.argmin(0);return d.min(0),k
d,k=who(a,b);print('within 2%',(d<.02).sum(),'of',len(a),C.Counter(f'{P[q][0]} taken for {P[q][1]}' for q in k[d<.02]).most_common())
r=np.random.default_rng(1);print('chance: shuffled',np.mean([(who(a,r.permutation(b))[0]<.02).sum() for _ in range(300)]).round(1),'max',max((who(a,r.permutation(b))[0]<.02).sum() for _ in range(300)))
j=np.where(g&(np.abs(new)<.02))[0];print([(M['name'][q],M['ref'][q],z[q],new[q],M['rmag'][q],T['basis'][q],F['S'][q],F['V'][q],F['D'][q]) for q in j])
ly=np.array([(1+z_)*1 for z_ in a]);g7=lambda z:np.array([0]) 
def age(z):
    x=np.linspace(0,z,400);return 13.97*np.trapezoid(1/((1+x)*np.sqrt(.3*(1+x)**3+.7)),x)
dd=np.array([abs(age(p)-age(max(q,0))) for p,q in zip(a,b)]);print('light years off median',np.median(dd).round(2),'over 2 billion',(dd>2).sum(),'over 5',(dd>5).sum())
