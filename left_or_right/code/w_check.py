# second Webb version: blind eye against program, COIN STILL ON (no direction on the sky is computed here)
import json,re,numpy as np
M=json.load(open('w_map.json')); A={int(a):b for l in open('eyew_answers.txt') for a,b in re.findall(r'(\d+)([LR])',l.split(':',1)[1])}
E=np.array([(i,float(m['H']),{'L':1,'R':-1}.get(A.get(i),0),m['used']) for i,m in enumerate(M)]); f=np.array([m['name'].rsplit('_',1)[0] for m in M])
s=E[:,2]!=0; n=E[:,3]==0; w=E[:,1]*E[:,2]<0
print('all',len(E),'readable',s.sum(),'| not seen before',n.sum(),'readable',(n&s).sum(),'eye against program: wrong',(n&s&w).sum(),f'= {100*(n&s&w).sum()/(n&s).sum():.1f} %')
for l in(.4,.5,.6,.7): k=n&s&(abs(E[:,1])>l); print(' |H|>',l,k.sum(),'wrong',(k&w).sum(),f'{100*(k&w).sum()/k.sum():.1f} %')
for x in sorted(set(f)):
    k=s&(f==x); L=(E[k,2]>0).sum(); print(f'coin on: {x[:28]:30s} readable {k.sum():4d} "L" {L:4d} share {L/k.sum():.3f} +- {.5/k.sum()**.5:.3f}')
L=(E[s,2]>0).sum(); print('coin on, all: share',round(L/s.sum(),4),'+-',round(.5/s.sum()**.5,4),'| program coin on, all 1225:',round((E[:,1]>0).mean(),4)); print('strong disagreements',[int(e[0]) for e in E if e[2]*e[1]<-.55])
