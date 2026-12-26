# photons of the Swift X-ray telescope at each place: 30 arcsec circle, ring 60-150 arcsec for the background, 0.3-2 and 0.3-1 keV, grades 0-12
import glob,numpy as np
from fitsmin import hdus
P={'J0415':(63.81962,-19.48850,['00014137']),'J0515':(78.87462,-62.04132,['00014136']),'J0936':(144.17501,11.23081,['00014339']),'J0930':(142.67158,-14.63859,['00093316','00092729'])}
for n,(ra,de,ids) in P.items():
    T={}
    for f in sorted(x for i in ids for x in glob.glob(f'swift/sw{i}*xpc*_cl.evt.gz')):
        H,d=[x for x in hdus(f) if x[0].get("EXTNAME")=="EVENTS"][0]
        k=[c for c in range(1,60) if H.get(f'TTYPE{c}') in('X','Y')]; kx,ky=k[0],k[1]
        x0=H[f'TCRPX{kx}']+(ra-H[f'TCRVL{kx}'])*np.cos(np.radians(H[f'TCRVL{ky}']))/H[f'TCDLT{kx}']; y0=H[f'TCRPX{ky}']+(de-H[f'TCRVL{ky}'])/H[f'TCDLT{ky}']
        r=np.hypot(d['X']-x0,d['Y']-y0)*abs(H[f'TCDLT{ky}'])*3600; E=d['PI']*.01; ok=d['GRADE']<=12
        s=''
        for lo,hi in ((.3,.5),(.5,1),(1,2),(2,10)):
            q=ok&(E>=lo)&(E<hi); a=(q&(r<30)).sum(); b=(q&(r>60)&(r<150)).sum()*30**2/(150**2-60**2); s+=f' {lo}-{hi}: {a} (bg {b:.2f})'
        print(n,f[8:19],H['DATE-OBS'][:10],'%.0f s'%H['EXPOSURE'],s,'| radii',np.round(np.sort(r[ok&(E<2)&(E>=.3)&(r<30)]),0)[:12])
