import numpy as np
O=np.load('s2_all.npy')  # num n rmin rmax | n0 e0 s0 b0 | n2 e2 s2 b2 | n4 e4 s4 b4 | h1 e | h2 e | p10 e | mag
n0,e0,n2,e2,n4,e4=O[:,4],O[:,5],O[:,8],O[:,9],O[:,12],O[:,13];h1,g1,h2,g2,p,pe=O[:,16:22].T
def sel(sg):
    k=(sg*(n0-2)>5*e0)&(sg*(n0-2)>.5)&(sg*(n2-2)>5*e2)&(sg*(n2-2)>.5)
    k2=k&(sg*(h1-2)>.5)&(sg*(h2-2)>.5)&(sg*(p-2)>.5); return k,k2,k2&(sg*(n4-2)>3*e4)&(sg*(n4-2)>.5)
for sg,t in((-1,'LOW (own light side)'),(1,'HIGH (comet side)')):
    a,b,c=sel(sg);print(t,'both models',a.sum(),'halves+phase10',b.sum(),'also 4-term',c.sum())
    for o in O[b][np.argsort(-np.abs((O[b][:,8]-2)/O[b][:,9]))][:25]: print(f'  {int(o[0]):6d} visits {int(o[1])} r {o[2]:.2f}-{o[3]:.2f} | n0 {o[4]:.2f}±{o[5]:.2f} n2 {o[8]:.2f}±{o[9]:.2f} n4 {o[12]:.2f}±{o[13]:.2f} | halves {o[16]:.2f} {o[18]:.2f} ph>10 {o[20]:.2f} | scatter {o[6]:.2f}->{o[10]:.2f} mag {o[22]:.1f}')
# bias with brightness and with range of distance
g=e2<.2
for lo,hi in((8,15),(15,17),(17,18),(18,19),(19,20),(20,21)):
    k=g&(O[:,22]>=lo)&(O[:,22]<hi); print('mag',lo,hi,k.sum(),'median n',np.median(n2[k]).round(3) if k.any() else '','±',(1.25*np.std(n2[k])/np.sqrt(max(1,k.sum()))).round(3))
z=(n2-2)/e2;print('share beyond 5 sigma low/high',(z<-5).mean(),(z>5).mean())
