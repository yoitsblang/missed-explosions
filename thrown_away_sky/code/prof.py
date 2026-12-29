# height profile of the glowing nitrogen ions: light of the 391 nm band head against the height of the lowest sunlight, storm passages against quiet nights -> prof.json, prof.png
import json,numpy as np,warnings; warnings.simplefilter('ignore')
from astropy.utils import iers; iers.conf.auto_download=False; iers.conf.iers_degraded_accuracy='warn'
from astropy.time import Time; from astropy.coordinates import *; import astropy.units as u
loc=EarthLocation(lat=32.78*u.deg,lon=-105.82*u.deg,height=2788*u.m); R=6371.
O=[o for o in json.load(open('twl.json')) if o['cont']<40]; P={(int(p[0]),int(p[1])):p for p in json.load(open('plates.json'))}
RAY=1e-17/(6.626e-27*2.998e10/3.911e-5)/(np.pi*1.5**2*(np.pi/180/3600)**2)*4*np.pi/1e6; print('1 unit = %.4f Rayleigh'%RAY)
def geo(o):
    p=P[(o['plate'],o['mjd'])]; t=Time(o['t']); f=AltAz(obstime=t,location=loc); k=SkyCoord(float(p[4]),float(p[5]),unit='deg').transform_to(f); s=get_sun(t).transform_to(f); zz=np.pi/2-k.alt.rad; sc=np.arcsin(R*np.sin(zz)/(R+o['h'])); return float(np.degrees(zz)),float(np.cos(sc)),float(k.az.deg),float(s.az.deg)
q=[o for o in O if o['dst']>-30 and 250<o['h']<1300]; x=np.log([o['h'] for o in q]); y=np.log([max(o['n391'],10) for o in q]); c=np.polyfit(x,y,1)
out=[]
for pl,mj in ((362,51999),(554,52000),(1868,53318),(1923,53319),(314,51641)):
    S=sorted([o for o in O if o['plate']==pl and o['mjd']==mj and o['h']<1300],key=lambda o:o['t']); H=[];I=[];E=[]; print('plate',pl,mj)
    for o in S:
        zd,cs,az,saz=geo(o); b=np.exp(np.polyval(c,np.log(o['h']))); net=(o['n391']-b)*RAY; e=np.hypot(b*.6,20)*RAY; col=net*cs*1e6/.05; H.append(o['h']); I.append(net*cs); E.append(e*cs)
        out.append(dict(plate=pl,mjd=mj,t=o['t'],h=o['h'],zd=round(zd),rayleigh=round(o['n391']*RAY,1),quiet=round(b*RAY,1),vertical_net=round(net*cs,1),err=round(e*cs,1),ions_cm2=float('%.2g'%col),dst=o['dst'])); print('  ',o['t'],'sunlit above %4.0f km, zenith dist %2.0f | %5.0f R, quiet %3.0f, vertical net %5.0f +- %3.0f R = %.1e ions/cm2'%(o['h'],zd,o['n391']*RAY,b*RAY,net*cs,e*cs,col))
    H=np.array(H);I=np.array(I);E=np.array(E); k=(I>1.5*E); 
    if k.sum()>=2: 
        W=I[k]/E[k]; p,=np.polyfit(H[k],np.log(I[k]),1,w=W)[:1]; rng=np.random.default_rng(1); b=[]
        for _ in range(2000): z=np.log(np.clip(I[k]+E[k]*rng.normal(size=k.sum()),1,None)); b.append(-1/np.polyfit(H[k],z,1,w=W)[0])
        hs=-1/p; lo,hi=np.percentile(b,[16,84]); print('   scale height %.0f km (%.0f to %.0f) from %d heights'%(hs,lo,hi,k.sum())); out[-1]['H']=[round(hs),round(lo),round(hi)]
json.dump(out,open('prof.json','w'))
