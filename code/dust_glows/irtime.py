# timing: does the light flash come just before/at the start of the infrared flare?  for every hit: time of the brightest 60 days (green) minus infrared start
import json,numpy as np,re; import irplot as P
O=json.load(open('irvet.json')); H=json.load(open('irhunt.json')); D=[]
for o in O:
    n=o['n'].split()[-1]; Z=P.ztf(n,30); 
    if 'g' not in Z or 'r' not in Z: continue
    g=Z['g'][0]; q=g[g[:,3]>=4]; 
    if len(q)<5: q=g
    i=q[:,1].argmax(); t=2018+(q[i,0]-58119)/365.25; D.append((o['n'][:24],bool(o['tns']),o['ir'],round(t,2),round(t-o['ir'],2),round(q[i,1]),round(q[i,1]/Z['g'][1],2),round(q[0,0]/365.25-58119/365.25+2018,2)))
d=np.array([x[4] for x in D]); print(len(D),'within -1.0..+0.7 yr:',((d>-1)&(d<.7)).sum()); print(np.histogram(d,np.arange(-4,8,.5)))
n=np.array([x[4] for x in D if not x[1]]); print('not in TNS',len(n),((n>-1)&(n<.7)).sum()); print(np.histogram(n,np.arange(-4,8,.5))[0])
for x in sorted(D,key=lambda x:x[4]): print(x)
