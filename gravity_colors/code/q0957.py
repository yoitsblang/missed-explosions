import json,math,numpy as np
from astropy.coordinates import SkyCoord,FK4,FK5,ICRS
import astropy.units as u
G=json.load(open('g4.json'))['Q0957+561']
g=sorted(G,key=lambda x:float(x['phot_g_mean_mag'])); B,A=g[0],g[1]
cA=SkyCoord(float(A['ra'])*u.deg,float(A['dec'])*u.deg); cB=SkyCoord(float(B['ra'])*u.deg,float(B['dec'])*u.deg)
s=cA.separation(cB).to(u.mas).value; pa=cB.position_angle(cA).to(u.deg).value
print('Gaia  B->A  sep %.4f mas  PA %.6f deg (J2000/ICRS)'%(s,pa))
# radio, Gorenstein 1988, B1950: A1-B1 = (-1.25271, +6.04662) +-0.00004
x,y=-1252.71,6046.62; sr=math.hypot(x,y); par=math.degrees(math.atan2(x,y))%360
print('radio B->A  sep %.4f mas  PA %.6f deg (B1950)'%(sr,par))
# rotate: transform Gaia B and A to FK4 B1950 (observed epoch 1985)
for et in ('B1950','J1985'):
    f=FK4(equinox='B1950',obstime=et)
    a,b=cA.transform_to(f),cB.transform_to(f)
    d=(a.ra-b.ra).to(u.mas).value*math.cos((a.dec+b.dec).to(u.rad).value/2),(a.dec-b.dec).to(u.mas).value
    s2=a.separation(b).to(u.mas).value; p2=b.position_angle(a).to(u.deg).value
    print('Gaia in FK4',et,'dx,dy %.4f %.4f sep %.4f PA %.6f'%(d[0],d[1],s2,p2))
    print('  along %.4f mas  across %.4f mas'%(s-sr,math.radians(p2-par)*sr))
