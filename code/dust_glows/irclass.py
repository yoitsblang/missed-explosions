# what I saw when looking at each light curve (ir/new_*.png), plus measured numbers -> ir/class.json
import json,numpy as np,irplot as P
O={o['n'].split()[-1]:o for o in json.load(open('irvet.json'))}; N=json.load(open('ir/neo.json')); yr=lambda t:2018+(t-58119)/365.25
A='''J122651.90+403710.3 J175530.97+712404.4 J231703.06+261401.2 J081016.72+490819.5 J094045.52-043910.0 J010632.13+271928.3 J115139.11-021249.4 J102713.78+150533.8 J153653.09+315115.6 J031424.04-143910.7 J224300.62-125800.5 J051101.46-144626.3 J134821.39+024914.9 J105515.41+694802.1 J030741.17+391058.7 J043008.65-152449.0 J023709.98+093351.7 J020958.46+041216.9 J170859.29+315215.0 J103116.41+322911.6 J104820.88+282106.6 J005356.67+295011.5 J070513.59+085011.2 J141537.79+374406.4 J162343.77+321006.6 J004647.21+151846.1 J034553.44+084157.6 J164442.04+012912.4 J050942.99-105353.1 J112200.67+484319.6 J034743.31-145010.4 J133801.79-085910.7 J085040.09+254753.6 J082358.62+514252.0 J113912.40+462823.5 J044504.91-213248.4 J114211.66+174833.9 J235410.21+162837.0 J044102.40+055910.5 J065257.81+564141.7'''.split()
W='J070309.40+505944.8 J164938.78+262515.7 J184216.24+213705.5 J155929.31+275404.6 J033949.02+135506.0 J230206.50+121911.6 J080829.67+212423.6 J063652.22+693033.6 J082556.17+402000.0 J030441.42+144044.4 J015610.73+103709.0'.split()
print([a for a in A+W if a not in O],len(A),len(W)); K=list(O); f=lambda n:[k for k in K if k.startswith(n[:10])][0]
R=[]
for n,o in O.items():
    c='A' if any(n[:10]==a[:10] for a in A) else 'W' if any(n[:10]==a[:10] for a in W) else ('T' if o['tns'] else 'Q'); Z=P.ztf(n,20); d=dict(n=n,cls=c,ra=o['ra'],de=o['de'],z=o['z'],w12=o['w12'],ir=o['ir'],st=o['st'],tns=o['tns'],an=o['an'],vv=o['vv'],al=o['al'],mq=o['mq'],sdss=o['sdss'])
    t0=o['ir']
    for b in 'gr':
        if b not in Z: continue
        v=Z[b][0]; y=yr(v[:,0]); m=(y>t0-1.3)&(y<t0+1.3)&(v[:,3]>1); q=v[m]
        if len(q)<2: continue
        s=np.array([np.average(q[max(0,i-1):i+2,1],weights=q[max(0,i-1):i+2,2]**-2.) for i in range(len(q))]); i=s.argmax(); w=q[max(0,i-1):i+2]; e=(w[:,2]**-2.).sum()**-.5
        d[b]=dict(peak=round(float(s[i]),1),err=round(float(e),1),year=round(float(yr(q[i,0])),2),base=round(Z[b][1],1)); r=v[(y>t0+2.5)&(v[:,3]>1)]; d[b]['late_rms']=round(float(1.48*np.median(abs(r[:,1]-np.median(r[:,1])))),1) if len(r)>4 else None
    r=N.get(n) or []; pre=[x[3] for x in r if x[3] and yr(x[0])<t0-.6]; post=[x[3] for x in r if x[3] and yr(x[0])>=t0-.1]
    if len(pre)>2 and post: b0=np.median(pre); d['w1x']=round(max(post)/b0,2); d['w1rms']=round(float(np.std(pre)/b0),3); d['w1t']=round(float(yr([x[0] for x in r if x[3]==max(post)][0])),2)
    R.append(d)
json.dump(R,open('ir/class.json','w'))
for c in 'AWQ':
    print('==',c)
    for d in sorted([d for d in R if d['cls']==c],key=lambda d:-d['st']): print(d['n'][:19].ljust(20),'z',d['z'][:5].ljust(5),'W12',d['w12'],'IR',d['ir'],'W1x',d.get('w1x'),'rms',d.get('w1rms'),'g',(lambda q:(q['peak'],q['err'],q['year'],q['late_rms']) if q else None)(d.get('g')),'r',(lambda q:(q['peak'],q['err'],q['year'],q['late_rms']) if q else None)(d.get('r')),d['mq'],d['sdss'][:9],'vV' if d['vv'] else '','An' if d['an'] else '',[a[0] for a in d['al']])
