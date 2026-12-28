import io,urllib.request,urllib.parse,numpy as np; from concurrent.futures import ThreadPoolExecutor as T; from astropy.io import fits; from PIL import Image
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
def get(h,ra,de,f,N,fmt='fits'):
    u='https://alasky.cds.unistra.fr/hips-image-services/hips2fits?'+urllib.parse.urlencode(dict(hips=h,width=N,height=N,fov=f,projection='TAN',coordsys='icrs',ra=ra,dec=de,format=fmt))
    r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research script'}),timeout=60).read()
    return np.array(Image.open(io.BytesIO(r)).convert('RGB')) if fmt=='jpg' else fits.getdata(io.BytesIO(r)).astype(float)
P=[('The disc',235.56687,-43.03325),('Galaxy 5, for comparison',140.95955,-64.54489)]; Hs=[('CDS/P/DECaPS/DR2/color',640,'jpg'),('wfau.roe.ac.uk/P/VISTA/VHS/J',480,'fits'),('CDS/P/WISE/WSSA/12um',240,'fits')]; f=.05
with T(6) as p: R=list(p.map(lambda a:get(a[0][0],a[1][1],a[1][2],f,a[0][1],a[0][2]),[(h,q) for q in P for h in Hs]))
def sm(d,ps):
    m=np.nanmedian(d); s=1.48*np.nanmedian(abs(d-m)); k=np.nan_to_num(d,nan=9e9)>m+3.5*s
    for _ in range(4): k=k|np.roll(k,1,0)|np.roll(k,-1,0)|np.roll(k,1,1)|np.roll(k,-1,1)
    a=np.where(k,0,np.nan_to_num(d-m)); w=(~k).astype(float); S=6/ps/2.355; x=np.arange(-40,41); g=np.exp(-.5*(x/S)**2)
    c=lambda z:np.apply_along_axis(lambda v:np.convolve(v,g,'same'),1,np.apply_along_axis(lambda v:np.convolve(v,g,'same'),0,z)); return c(a)/np.maximum(c(w),1e-3)
fig,ax=plt.subplots(2,3,figsize=(12,8.6),facecolor='white'); T_=['Visible light','Near infrared: starlight\n(stars in front cut out, smoothed)','Heat light, 12 micron: dust']; e=f*1800
for i in range(2):
    for j in range(3):
        d=R[i*3+j]; a=ax[i,j]
        if j==0: a.imshow(d,extent=(-e,e,-e,e))
        elif j==1: z=sm(d,f*3600/480)*(1.87 if i==0 else 1); a.imshow(z,extent=(-e,e,-e,e),origin='lower',cmap='gray',vmin=-3,vmax=7)
        else: z=d-np.nanmedian(d); a.imshow(z,extent=(-e,e,-e,e),origin='lower',cmap='inferno',vmin=-6,vmax=22)
        a.add_patch(plt.Circle((0,0),33 if i==0 else 24,fill=False,ec='#f47230',lw=1.4,ls='--')); a.set_xticks([]); a.set_yticks([])
        if i==0: a.set_title(T_[j],fontsize=12)
        if j==0: a.set_ylabel(P[i][0],fontsize=12)
fig.text(.5,.015,'Every picture is 3 arcminutes wide. Same scale of grey and colour in both rows. Pictures: DECaPS DR2 (Dark Energy Camera), VISTA VHS, NASA WISE (map without stars: Meisner & Finkbeiner).',ha='center',fontsize=8.5,color='#444'); plt.tight_layout(rect=(0,.03,1,1)); plt.savefig('t/dust_compare.png',dpi=130)
Image.fromarray(get('CDS/P/DECaPS/DR2/color',235.56687,-43.03325,.05,1200,'jpg')).save('t/dust_ball.jpg',quality=90)
