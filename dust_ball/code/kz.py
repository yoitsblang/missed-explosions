import sys,io,urllib.request,urllib.parse,numpy as np; sys.path.insert(0,'../edge'); from viz import viz; from astropy.io import fits
n,ra,de=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]); N=1200; f=.08; ps=f*3600/N
u='https://alasky.cds.unistra.fr/hips-image-services/hips2fits?'+urllib.parse.urlencode(dict(hips='wfau.roe.ac.uk/P/VISTA/VHS/J',width=N,height=N,fov=f,projection='TAN',coordsys='icrs',ra=ra,dec=de,format='fits'))
r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research script'}),timeout=60).read(); d=fits.getdata(io.BytesIO(r)).astype(float); H=fits.getheader(io.BytesIO(r)); sg=-1 if H['CDELT1']<0 else 1
z=[]; yy,xx=np.mgrid[:N,:N]
for q in viz('II/246/out',ra,de,140,'RAJ2000,DEJ2000,Jmag',3,2):
    try: a,b,m=map(float,q[:3])
    except Exception: continue
    if not 13<m<15.5: continue
    X=(N-1)/2+sg*(a-ra)*np.cos(np.radians(de))*3600/ps; Y=(N-1)/2+(b-de)*3600/ps
    if not(25<X<N-26 and 25<Y<N-26): continue
    x0,y0=int(X)-24,int(Y)-24; c=d[y0:y0+49,x0:x0+49]; rr=np.hypot(xx[y0:y0+49,x0:x0+49]-X,yy[y0:y0+49,x0:x0+49]-Y)*ps; F=(c[rr<2.5]-np.nanmedian(c[(rr>4)&(rr<5.7)])).sum()*ps*ps
    if F>0: z.append(m+2.5*np.log10(F))
print(n,len(z),'J zero point per sq arcsec %.2f +- %.2f'%(np.median(z),1.48*np.median(abs(np.array(z)-np.median(z)))))
