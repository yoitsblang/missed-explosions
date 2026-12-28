# TESScut light curves with the clock of the star itself (barycentric time for its own position, not for the middle of the chip). keeps only the light curve
import io,os,zipfile,urllib.request,time,numpy as np
from astropy.io import fits; from astropy.time import Time; from astropy.coordinates import SkyCoord,EarthLocation; import astropy.units as u
from tess import UA,sectors,lcurve
G=EarthLocation.from_geocentric(0,0,0,unit=u.m)
def lc(i,ra,dec,s,D='lc2',sz=11):
    f=f'{D}/{i}_{s}.npz'; os.makedirs(D,exist_ok=True)
    if os.path.exists(f): z=np.load(f); return z['t'],z['y']
    for k in range(3):
        try: b=urllib.request.urlopen(urllib.request.Request(f'https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra={ra:.5f}&dec={dec:.5f}&y={sz}&x={sz}&units=px&sector={s}',headers=UA),timeout=110).read(); break
        except Exception as e:
            if k==2: raise
            time.sleep(5)
    z=zipfile.ZipFile(io.BytesIO(b)); d=fits.open(io.BytesIO(z.read(z.namelist()[0])))[1].data; t0,tc=d['TIME'].astype(float),d['TIMECORR'].astype(float); ok=np.isfinite(t0)&np.isfinite(tc)&(t0>0); raw=(t0-tc)[ok]
    n=np.linspace(raw[0],raw[-1],40); c=Time(n+2457000,format='jd',scale='tdb',location=G).light_travel_time(SkyCoord(ra*u.deg,dec*u.deg)).to_value('day')
    t=raw+np.interp(raw,n,c)+56999.5; t,y,_=lcurve(t,d['FLUX'].astype('f4')[ok],d['QUALITY'][ok]); k=np.isfinite(y); np.savez_compressed(f,t=t[k],y=y[k].astype('f4')); return t[k],y[k]
