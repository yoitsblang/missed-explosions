import numpy as np; from astropy.coordinates import SkyCoord; import astropy.units as u
ra,de,pr,pd=227.58673,-62.66771,-5.968,-3.488; c=SkyCoord(ra*u.deg,de*u.deg,pm_ra_cosdec=pr*u.mas/u.yr,pm_dec=pd*u.mas/u.yr).galactic; print('l %.2f b %.2f  mu_l %.2f mu_b %.2f'%(c.l.deg,c.b.deg,c.pm_l_cosb.value,c.pm_b.value))
R0,V=8.2,232.; U,Vs,W=11.1,12.2,7.3; l,b=c.l.rad,c.b.rad
for d in(.7,.9,2,3.3,5,7,9,10,12,14,17):
    R=np.sqrt(R0**2+d*d-2*R0*d*np.cos(l)); w=V/R; vt=(R0*(w-V/R0)*np.cos(l)-w*d*np.cos(b)) -(-U*np.sin(l)+Vs*np.cos(l)); vb=-R0*(w-V/R0)*np.sin(l)*np.sin(b)-(-(U*np.cos(l)+Vs*np.sin(l))*np.sin(b)+W*np.cos(b)); print('%5.1f kpc: expected mu_l %.2f mu_b %.2f mas/yr; velocity against that %.0f, %.0f km/s; R %.1f z %.2f kpc'%(d,vt/4.74/d,vb/4.74/d,(c.pm_l_cosb.value-vt/4.74/d)*4.74*d,(c.pm_b.value-vb/4.74/d)*4.74*d,R,d*np.sin(b)))
# Frew surface brightness - radius (S Halpha dereddened)
for th in(1.2,1.5,2.0):
    S=2.86*1.79e-12/(np.pi*th**2)*206265**2; lr=(np.log10(S)+5.34)/-3.63; print('radius %.1f arcsec -> log S %.2f r %.3f pc, distance %.1f kpc'%(th,np.log10(S),10**lr,10**lr/th*206.265))
