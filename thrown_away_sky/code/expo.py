# line strengths in every single exposure of the three storm nights -> expo.json
import glob,json,numpy as np; from astropy.io import fits; from datetime import datetime,timedelta
W=dict(N2p3914=(3905,3918),N2p4278=(4268,4282),OII4650=(4636,4656),NII5004=(4999,5010),N5199=(5194,5206),O5577=(5571,5587),Na5893=(5884,5904),O6300=(6295,6309),O6364=(6359,6372),O7774=(7768,7783),O8446=(8441,8456),OH8885=(8876,8896),Hg4358=(4353,4366)); R=[]
for f in sorted(glob.glob('ex/s_*.fits')):
    p,m,fi=f.replace('\\','/').split('/')[1][2:-5].split('_'); h=fits.open(f)
    for x in h[4:]:
        L=10**x.data['loglam'].astype(float); o=np.argsort(L); L=L[o]; s=x.data['sky'].astype(float)[o]; mk=x.data['ivar'][o]; t=(datetime(1858,11,17)+timedelta(seconds=float(x.header['TAI-BEG'])))
        d=dict(plate=int(p),mjd=int(m),fiber=int(fi),cam=x.name[:2],exp=x.name[3:11],t=t.isoformat()[:16],s=float(x.header['EXPTIME']))
        for k,(a,b) in W.items():
            if L[0]<a-30 and L[-1]>b+30:
                i=(L>a)&(L<b); j=((L>a-28)&(L<a-6))|((L>b+4)&(L<b+26)); d[k]=round(float(((s[i]-np.median(s[j]))*np.gradient(L)[i]).sum()),1)
        R.append(d)
json.dump(R,open('expo.json','w'))
E=sorted({(r['t'],r['plate'],r['exp']) for r in R if r['mjd']}); 
for t,p,e in E:
    for f in ({r['fiber'] for r in R if r['plate']==p}):
        a={}; [a.update(r) for r in R if r['exp']==e and r['plate']==p and r['fiber']==f]
        if f<320: print(t,p,int(a['s']),' '.join(f"{k}:{a.get(k,float('nan')):.0f}" for k in W))
