from ions import *
from scipy.stats import binomtest
W=civ_only(); a=np.array([(i,t[7],t[10],b,S[i,7],S[i,4],S[i,6],DD['Z'][i],WD[int(t[5])],abs(t[9])) for i,(t,b) in W.items()],float)
def show(nm,s): d=(a[s,1]<0).sum(); n=s.sum(); print(f"{nm:34s} deeper in newer {d:3d} / {n:3d}  = {d/max(n,1):.2f}")
show('all',np.ones(len(a),bool))
for lo,hi in ((1262,1320),(1320,1380),(1415,1450),(1450,1480),(1480,1505),(1505,1531)): show(f'rest {lo}-{hi}',(a[:,2]>=lo)&(a[:,2]<hi))
for lo,hi in ((-1,.01),(.01,.8),(.8,1.1)): show(f'BAL flag of Sloan {lo}-{hi}',(a[:,4]>lo)&(a[:,4]<=hi))
for w in WID: show(f'width {w}',a[:,8]==w)
for lo,hi in ((50000,54500),(54500,55500),(55500,56500),(56500,57500),(57500,59500)): show(f'Sloan date MJD {lo}-{hi}',(a[:,5]>=lo)&(a[:,5]<hi))
for lo,hi in ((2.4,2.7),(2.7,3),(3,3.5),(3.5,4.3)): show(f'redshift {lo}-{hi}',(a[:,7]>=lo)&(a[:,7]<hi))
for lo,hi in ((6,8),(8,12),(12,99)): show(f'score {lo}-{hi}',(a[:,9]>=lo)&(a[:,9]<hi))
for lo,hi in ((.0,.2),(.2,.35),(.35,9)): show(f'size {lo}-{hi}',(abs(a[:,1])>=lo)&(abs(a[:,1])<hi))
