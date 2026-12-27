import json,os,numpy as np
from e5_an import *
W=json.load(open('e5/planb.json'))
def one(w,sh=0.):
    f=f"e5/{w['id']}_{w['s']}.npz"
    if not os.path.exists(f): return None
    z=np.load(f)
    if len(z['t'])<60: return None
    t,F=z['t'],z['F'].astype(float);r,s=light(t,F,(0,0));B,S=snr(t,r,w['L']);i=np.abs(B[:,0]-w['t']-sh)<w['h'];k=ix[w['id']];fl=10**(.4*(20.44-o['gm'][k]+.45))*.75;dep=1-10**(-.4*np.median([d for _,d in w['d']]));cov=len(set(np.round(B[i,0]*12)))/(2*w['h']*12);nz=np.median([rob(B[B[:,1]==D,2]) for D in set(B[:,1])])/fl
    if cov<.5: return dict(cov=cov)
    j=np.where(i)[0][S[i].argmin()];oth=[]
    for of in OFF[1:]:
        r2,_=light(t,F,of);B2,S2=snr(t,r2,w['L']);z2=np.abs(B2[:,0]-B[j,0])<.3;oth.append(round(float(-S2[z2].min()),1) if z2.any() else None)
    return dict(cov=cov,snr=float(-S[j]),at=float(B[j,0]),depT=float(-B[j,2]/fl),dep=float(dep),need=float(.25*dep/nz),oth=oth)
for w in W:
    x=one(w);c=[one(w,sh) for sh in(-8,-5.5,-3,3,5.5,8)];c=[round(y['snr'],1) for y in c if y and 'snr' in y]
    if not x or 'snr' not in x: print(w['id'],w['s'],'no light',x);continue
    v='SEEN' if x['snr']>5 and .25<x['depT']/x['dep']<2.5 and all(a is None or a<x['snr']/2 for a in x['oth']) else 'not seen, good light' if x['need']>5 and x['cov']>.9 else 'undecided';print(w['id'],'kind',w['kind'],'s',w['s'],'n',w['n'],'calc %.2f +- %.2f at %.2f'%(w['t'],w['h'],x['at']),'S/N %.1f depth %.3f of %.3f'%(x['snr'],x['depT'],x['dep']),'quarter depth would be %.0f sigma, cover %.2f'%(x['need'],x['cov']),v,'| moved windows',c)
