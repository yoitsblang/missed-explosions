# does the fall of the sodium lamps survive when only the same kind of pointing is compared? (zenith distance, direction, season)
import json,glob,numpy as np,warnings; warnings.simplefilter('ignore')
from astropy.utils import iers; iers.conf.auto_download=False; iers.conf.iers_degraded_accuracy='warn'
from astropy.time import Time; from astropy.coordinates import *; import astropy.units as u
loc=EarthLocation(lat=32.78*u.deg,lon=-105.82*u.deg,height=2788*u.m)
P={(int(p[0]),int(p[1])):p for p in json.load(open('plates.json'))}; K=[]
for f in sorted(glob.glob('old/*.npz')): K+=[tuple(map(int,k[:2])) for k in np.load(f)['k']]
z=np.load('lamps.npz'); n=len(K); assert (z['M'][:n]==[k[1] for k in K]).all(); Y=2000+(z['M'][:n]-51544)/365.25; a=((z['Na_4978_83']+z['Na_5683_88'])[:n])/np.where(Y<2009.75,2.25,1)
ok=[i for i in range(n) if K[i] in P]; p=[P[K[i]] for i in ok]; t=np.array([(float(x[6])+float(x[7]))/2/86400 for x in p]); print(len(ok),t[:3])
c=SkyCoord([float(x[4]) for x in p],[float(x[5]) for x in p],unit='deg').transform_to(AltAz(obstime=Time(t,format='mjd'),location=loc)); al=c.alt.deg; az=c.az.deg; a=a[ok]; Y=Y[ok]; g=(a>0)&(al>25); 
d=dict(all=g,high=g&(al>65),north=g&((az<70)|(az>290))&(al>40),south=g&(az>110)&(az<250)&(al>40),winter=g&((Y%1<.2)|(Y%1>.8)))
print('year '+' '.join('%8s'%k for k in d)); ref={k:np.median(a[v&(Y>=2010)&(Y<2015)]) for k,v in d.items()}
for y in range(2000,2020): print(y,' '.join('%4.0f(%3d)'%(np.median(a[v&(Y>=y)&(Y<y+1)])/ref[k]*100,(v&(Y>=y)&(Y<y+1)).sum()) if (v&(Y>=y)&(Y<y+1)).sum()>4 else '   -    ' for k,v in d.items()))
print('level north/south/high',{k:round(v,1) for k,v in ref.items()})
