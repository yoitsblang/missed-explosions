# control: the first and last exposures of quiet nights, N2+ 391 against the height of the sunlight -> twl.json
import json,random,urllib.request,io,time,os,sys,numpy as np,warnings; warnings.simplefilter('ignore')
from astropy.io import fits; from astropy.utils import iers; iers.conf.auto_download=False; iers.conf.iers_degraded_accuracy='warn'
from astropy.time import Time; from astropy.coordinates import *; import astropy.units as u
from datetime import datetime,timedelta
loc=EarthLocation(lat=32.78*u.deg,lon=-105.82*u.deg,height=2788*u.m); R=6371.
z=np.load('omni.npz'); T0=z['t'][0]
def dst(m): i=int((m-T0)*24); return float(np.nanmin(z['dst'][i-23:i+1]))
P=[p for p in json.load(open('plates.json')) if p[3]=='sdss' and int(p[1])<55000]
def sunalt(m): return get_sun(Time(m,format='mjd')).transform_to(AltAz(obstime=Time(m,format='mjd'),location=loc)).alt.deg
a=np.array([float(p[6])/86400 for p in P]); b=np.array([float(p[7])/86400 for p in P]); sa=sunalt(a+.004); sb=sunalt(b-.004)
C=[i for i in range(len(P)) if b[i]-a[i]<.3 and (sa[i]>-24 or sb[i]>-24)]; random.Random(5).shuffle(C); print('plates that touch twilight',len(C),flush=True)
# all storm ones, and 160 quiet ones
st=[i for i in C if dst(b[i])<=-80]; q=[i for i in C if dst(b[i])>-30][:160]; print('storm',len(st),'quiet',len(q),flush=True)
B='https://portal.nersc.gov/cfs/cosmo/data/sdss/dr17/sdss/spectro/redux'; O=[]; t0=time.time()
def low(t,ra,de):
    f=AltAz(obstime=t,location=loc); s=get_sun(t).transform_to(f); k=SkyCoord(ra,de,unit='deg').transform_to(f); zz=np.pi/2-k.alt.rad; hs=np.arange(100,2000,10.); d=-R*np.cos(zz)+np.sqrt((R*np.cos(zz))**2+2*R*hs+hs**2)
    pos=np.array([d*np.cos(k.alt.rad)*np.sin(k.az.rad),d*np.cos(k.alt.rad)*np.cos(k.az.rad),R+d*np.sin(k.alt.rad)]); sv=np.array([np.cos(s.alt.rad)*np.sin(s.az.rad),np.cos(s.alt.rad)*np.cos(s.az.rad),np.sin(s.alt.rad)]); al=sv@pos; pe=np.sqrt((pos**2).sum(0)-al**2); lit=(al>0)|(pe>R+20)
    return float(s.alt.deg),float(hs[np.argmax(lit)]) if lit.any() else 9999.
for n,i in enumerate(st+q):
    p=P[i]; b0=None
    for fi in (10,11,12,14):
        try: b0=urllib.request.urlopen(urllib.request.Request(f'{B}/{p[14]}/spectra/{int(p[0]):04d}/spec-{int(p[0]):04d}-{p[1]}-{fi:04d}.fits',headers={'User-Agent':'research script'}),timeout=60).read(); break
        except Exception as e: err=repr(e)[:50]
    if b0 is None: print('no',p[0],p[1],err,flush=True); continue
    for x in fits.open(io.BytesIO(b0))[4:]:
        if x.name[0]!='B': continue
        L=10**x.data['loglam'].astype(float); o=np.argsort(L); L=L[o]; s=x.data['sky'].astype(float)[o]; t=Time(float(x.header['TAI-BEG'])/86400+float(x.header['EXPTIME'])/172800,format='mjd'); g=np.gradient(L)
        def ln(a1,a2,c1,c2): j=((L>c1[0])&(L<c1[1]))|((L>c2[0])&(L<c2[1])); k=(L>a1)&(L<a2); return float(((s[k]-np.median(s[j]))*g[k]).sum())
        sun,h=low(t,float(p[4]),float(p[5])); O.append(dict(plate=int(p[0]),mjd=int(p[1]),t=t.iso[:16],sun=round(sun,1),h=h,dst=dst(t.mjd),n391=round(ln(3905,3918,(3922,3930),(3922,3930)),1),n428=round(ln(4268,4282,(4284,4300),(4284,4300)),1),cont=round(float(np.median(s[(L>4000)&(L<4040)])),2)))
    if n%20==0: print(n,round(time.time()-t0),'s',flush=True); json.dump(O,open('twl.json','w'))
json.dump(O,open('twl.json','w')); print('done',len(O))
