import numpy as np; from w4 import *
z=np.load('joint4.npz'); T,CX=z['T'],z['C']; h=np.load('hits4.npz'); H,R=h['H'],h['R']
# busy: a change in the C IV region slower than 0.085c (1420-1549 A) or more than 5 bands
b_=set(H[(H[:,10]>1424)&(H[:,10]<1549),0].astype(int)); cnt={}
for i in H[:,0].astype(int): cnt[i]=cnt.get(i,0)+1
busy=b_|{i for i,n in cnt.items() if n>4}; q=lambda a:np.array([int(i) not in busy for i in a])
print('busy',len(busy)); QT=q(T[:,0]); QC=q(CX[:,0])
for nm,A,Cc in (('QUIET',T[QT],CX[QC]),('BUSY',T[~QT],CX[~QC])):
  for p,l in enumerate(('NV','SiIV','GAP','LINE')):
    print(nm,l)
    for lo,hi in ((.06,.1),(.1,.15),(.15,.2),(.2,.254),(.254,.3),(.3,.45)):
        a=A[(A[:,11]==p)&(A[:,10]>=lo)&(A[:,10]<hi),4]; c=Cc[(Cc[:,9]==p)&(Cc[:,8]>=lo)&(Cc[:,8]<hi),2]; print('  ',lo,hi,*[f"{(a>=s).sum()}/{(c>=s).sum()/8:.1f}" for s in (4,5,6,7,8,10)])
o=T[QT&(T[:,10]>=.2)&(T[:,4]>=4.5)]
for t in o[np.argsort(-o[:,4])]: print(int(t[0]),f"z={t[1]:.3f} balp={t[2]:.1f} sn={t[3]:.0f} score={t[4]:.1f} w={WD[int(t[5])]} CIV {t[7]:+.2f} {('NV','SiIV','GAP','LINE')[int(t[11])]} {t[9]:+.2f} beta={t[10]:.3f}")
f=H[(H[:,10]<1190)&q(H[:,0])]; print('single forest bands in quiet quasars',len(f),'of',len(set(f[:,0])))
