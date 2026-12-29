# strengths of the elements in the winds that passed the blind reading, and what a wind above 0.26c would have shown
import sys; sys.argv=['x','5','6']
from fit import *
T=np.load('joint4.npz')['T']; J={}
for s in sorted(json.load(open('sure.json')),key=lambda s:-s['score']):
    if s['i'] in J: continue
    T0=T[(T[:,0]==s['i'])&(T[:,11]==0)&(abs(T[:,10]-s['b'])<.003)]; t=T0[np.argmax(T0[:,4])]; J[s['i']]=((t[0],t[1],t[2],t[3],t[4],t[5],t[6],t[7]),t[10])
O=run(J,'sure winds',lambda i:True,((.1,.125),(.125,.2),(.1,.2))); np.save('fitsure.npy',O,allow_pickle=True)
q_=lambda i:i not in busy
run({i:v for i,v in J.items() if q_(i)},'sure quiet',lambda i:True,((.1,.2),))
Tj=T[(T[:,11]==0)&(T[:,10]>=.06)&(T[:,10]<.08)]; K={}
for t in sorted(Tj,key=lambda t:-t[4]):
    i=int(t[0])
    if i in K or t[4]<(5 if q_(i) else 7): continue
    K[i]=((t[0],t[1],t[2],t[3],t[4],t[5],t[6],t[7]),t[10])
run(K,'same choice, slower',lambda i:True,((.06,.08),))
