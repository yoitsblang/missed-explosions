import urllib.request,urllib.parse,io,numpy as np; from astropy.io import fits; from astropy.wcs import WCS; from scipy.optimize import least_squares
def cut(h,ra,de,n=240,px=.262):
    for b in('alasky','alaskybis'):
        try: return fits.open(io.BytesIO(urllib.request.urlopen(urllib.request.Request(f'https://{b}.cds.unistra.fr/hips-image-services/hips2fits?'+urllib.parse.urlencode(dict(hips=h,width=n,height=n,fov=n*px/3600,projection='TAN',coordsys='icrs',ra=ra,dec=de,format='fits')),headers={'User-Agent':'research script'}),timeout=90).read()))[0]
        except Exception as e: s=e
    print(h,s)
def fit(I,x,y,r=9):
    x0,y0=int(round(x)),int(round(y)); S=I[y0-r:y0+r+1,x0-r:x0+r+1].astype(float); Y,X=np.mgrid[-r:r+1,-r:r+1]
    if S.shape!=(2*r+1,2*r+1): return None
    f=lambda p:(p[0]*np.exp(-.5*(((X-p[1])*np.cos(p[5])+(Y-p[2])*np.sin(p[5]))**2/p[3]**2+(-(X-p[1])*np.sin(p[5])+(Y-p[2])*np.cos(p[5]))**2/p[4]**2))+p[6]-S).ravel(); q=least_squares(f,[S.max()-np.median(S),0,0,2,2,.5,np.median(S)],loss='soft_l1',f_scale=max(1e-6,np.std(S)*.1)).x; return q
ra,de=227.58673,-62.66771; ST=[(227.6071,-62.6592)]
import sys; sys.path.insert(0,'../../edge'); from viz import viz
G=[(float(r[0]),float(r[1]),float(r[2])) for r in viz('I/355/gaiadr3',ra,de,32,'RA_ICRS,DE_ICRS,Gmag') if r[2]]
for h in('CDS/P/DECaPS/DR2/g','CDS/P/DECaPS/DR2/r','CDS/P/DECaPS/DR2/i','CDS/P/DECaPS/DR2/z'):
    u=cut(h,ra,de)
    if u is None: continue
    I=u.data; w=WCS(u.header); q=fit(I,*w.all_world2pix([[ra,de]],0)[0]); F=lambda q:abs(q[0]*q[3]*q[4])*2*np.pi; fw=2.355*.262
    R=[]
    for a,d,g in G:
        if 15.5<g<19 and np.hypot((a-ra)*.459,d-de)*3600>4:
            s=fit(I,*w.all_world2pix([[a,d]],0)[0])
            if s is not None and .5<abs(s[3])<6 and .5<abs(s[4])<6: R.append((g,abs(s[3])*fw,abs(s[4])*fw,F(s)))
    R=np.array(R); m=np.median(np.sort(R[:,1:3],1),0); o=sorted([abs(q[3])*fw,abs(q[4])*fw]); print(h.split('/')[-1],'object %.2f x %.2f arcsec, stars %.2f x %.2f (n %d) -> true size (FWHM) %.1f x %.1f'%(*o,*m,len(R),*[max(0,a*a-m.mean()**2)**.5 for a in o]),'flux',round(float(F(q)),2),'star flux at G=17 %.2f'%np.median(R[:,3]*10**(.4*(R[:,0]-17))),flush=True)
