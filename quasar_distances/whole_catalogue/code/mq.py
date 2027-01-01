import numpy as np
L=open('raw/milliquas.txt',encoding='latin1').read().split('\n');L=[l for l in L if l.strip()]
c=lambda a,b:[l[a:b].strip() for l in L]
z=np.array([float(x) if x else np.nan for x in c(76,82)])
T=[l[76:82].strip().endswith('00') for l in L]
ref=c(90,96);nam=c(83,89)
cand={'GAIA3','NBCKv3','NBCKDE','MQ',''}
typ=c(51,55);cls=[t[:1] if t[:1] in 'QABKNS' else '' for t in typ]
grp=np.array(['B' if np.isnan(a) else 'C' if (not k or r in cand or k=='S') else 'P' for a,r,k in zip(z,ref,cls)])
np.savez('mq.npz',ra=np.array([float(x) for x in c(0,11)]),de=np.array([float(x) for x in c(12,23)]),name=np.array(c(25,50)),typ=np.array(typ),cls=np.array(cls),rmag=np.array([float(x) if x else np.nan for x in c(56,61)]),com=np.array(c(68,71)),z=z,ref=np.array(ref),nref=np.array(nam),grp=grp,tenth=np.array(T))
import collections as C
print(len(L),C.Counter(grp));print(C.Counter(zip(grp,cls)).most_common(20));print('P tenth',C.Counter(np.array(ref)[(grp=='P')&np.array(T)]).most_common(12));print('C refs',C.Counter(np.array(ref)[grp=='C']).most_common(12))
