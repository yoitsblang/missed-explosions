import numpy as np
for n,k in (('joint4',('T','C')),('hits4',('H','R'))):
    z=[np.load(f'p{p}_{n}.npz') for p in range(3)]; np.savez(n+'.npz',**{a:np.concatenate([x[a] for x in z]) for a in k})
