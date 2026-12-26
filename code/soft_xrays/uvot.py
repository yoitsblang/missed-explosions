# Swift UVOT: 5 arcsec circle, ring 15-30 arcsec; zero points AB: UVW1 18.95, UVM2 18.54, UVW2 19.11
import sys,glob,numpy as np
from fitsmin import hdus
Z={'uw1':18.95,'um2':18.54,'uw2':19.11}
def meas(f,ra,de,R=5):
    b=f[-13:-10]; o=[]
    for H,d in hdus(f):
        if d is None or d.ndim!=2: continue
        cd=H['CDELT2']; x=H['CRPIX1']+(((ra-H['CRVAL1']+180)%360-180)*np.cos(np.radians(de)))/H['CDELT1']; y=H['CRPIX2']+(de-H['CRVAL2'])/cd; Y,X=np.indices(d.shape); r=np.hypot(X+1-x,Y+1-y)*cd*3600
        if not (0<x<d.shape[1] and 0<y<d.shape[0]): continue
        best=None
        q=r<R; an=(r>15)&(r<30); bg=np.median(d[an]) if np.median(d[an])>3 else d[an].mean(); c=d[q].sum(); n=c-bg*q.sum(); e=np.sqrt(c+bg*q.sum()*q.sum()/an.sum()); t=H['EXPOSURE']
        m=Z[b]-2.5*np.log10(max(n,.1)/t); o.append((b,H.get('DATE-OBS','')[:16],round(t),round(n,1),round(e,1),round(m,2),round(1.086*e/max(n,.1),2)))
    return o
P={'J0415':(63.81962,-19.48850,'00014137'),'J0515':(78.87462,-62.04132,'00014136'),'J0936':(144.17501,11.23081,'00014339'),'J0930':(142.67158,-14.63859,'0009')}
if __name__=='__main__':
    for n,(ra,de,i) in P.items():
        for f in sorted(glob.glob(f'swift/sw{i}*_sk.img.gz')):
            for x in meas(f,ra,de): print(n,f[8:19],*x)
