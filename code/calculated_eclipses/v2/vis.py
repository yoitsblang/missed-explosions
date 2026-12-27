# where on Earth can each eclipse be seen? dark sky (Sun lower than -12 deg) and star higher than 25 deg; hours inside the eclipse. geocentric times are good enough
import csv,sys,numpy as np
from astropy.time import Time
from astropy.coordinates import SkyCoord,get_sun
import astropy.units as u
from astropy.utils import iers
iers.conf.auto_download=False;iers.conf.iers_degraded_accuracy='ignore'
P='../../../'
SITE=dict(palomar_ztf=(33.36,-116.86),hawaii=(20.71,-156.26),us_east=(40,-77),europe_mid=(50,10),canary=(28.76,-17.88),south_africa=(-32.38,20.81),japan=(35.5,138),australia_east=(-31.3,149.1),chile=(-30.17,-70.8))
def alt(ra,de,lat,lon,gmst): h=np.radians(gmst+lon-ra);a,b=np.radians(lat),np.radians(de);return np.degrees(np.arcsin(np.sin(a)*np.sin(b)+np.cos(a)*np.cos(b)*np.cos(h)))
def rows(f):
    if f.endswith('second_witness/forecast.csv') and 0: pass
    for r in csv.DictReader(open(f,encoding='utf8')):
        m=float(r['mid_mjd_utc']);D=float(r['length_h'])/24;t=m+np.linspace(-D/2,D/2,81);T=Time(t,format='mjd');g=T.sidereal_time('mean','greenwich').deg;s=get_sun(T);ra,de=float(r['ra']),float(r['dec']);a1,d1,a2,d2=np.radians([s[40].ra.deg,s[40].dec.deg,ra,de]);sep=float(np.degrees(np.arccos(np.sin(d1)*np.sin(d2)+np.cos(d1)*np.cos(d2)*np.cos(a1-a2))))
        o=dict(gaia_dr4=r['gaia_dr4'],eclipse=r['eclipse'],mid_ut=r['mid_ut'],length_h=r['length_h'],error_h=f"{24*float(r['err_d']):.1f}",distance_from_sun_deg=round(sep));best=0
        for n,(la,lo) in SITE.items():
            a=alt(ra,de,la,lo,g);q=alt(s.ra.deg,s.dec.deg,la,lo,g);ok=(q<-12)&(a>25);o[n+'_dark_hours']=round(float(ok.mean()*D*24),1);o[n+'_sees_middle']=int(ok[40]);best=max(best,ok.mean())
        o['seen_from_no_place_listed']=int(best==0);yield o
if __name__=='__main__':
    for d in('second_witness','calculated_eclipses'):
        L=list(rows(P+d+'/forecast.csv'));w=csv.DictWriter(open(f'vis_{d}.csv','w',newline=''),list(L[0]));w.writeheader();w.writerows(L);print(d,len(L),'nowhere',sum(x['seen_from_no_place_listed'] for x in L),'near Sun <40',sum(x['distance_from_sun_deg']<40 for x in L),{n:(sum(x[n+'_dark_hours']>0 for x in L),sum(x[n+'_sees_middle'] for x in L)) for n in SITE},'middle seen from some place',sum(any(x[n+'_sees_middle'] for n in SITE) for x in L))
