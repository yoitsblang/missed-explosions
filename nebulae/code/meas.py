# python meas.py ra dec rad": light of a disc in the five DECaPS2 filters from the raw maps (HiPS FITS via hips2fits), stars left out
import sys,io,urllib.request,urllib.parse,numpy as np,time,json; from astropy.io import fits
a,d,rad=map(float,sys.argv[1:4]); st=.4; n=400; F={}
for b in 'grizY':
    u='https://alasky.cds.unistra.fr/hips-image-services/hips2fits?'+urllib.parse.urlencode(dict(hips='CDS/P/DECaPS/DR2/'+b,width=n,height=n,fov=n*st/3600,projection='TAN',ra=a,dec=d,format='fits'))
    for k in range(4):
        try: h=fits.open(io.BytesIO(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research script'}),timeout=90).read())); F[b]=h[0].data.astype(float); break
        except Exception as e: print(b,str(e)[:60]); time.sleep(3)
    if b in F: print(b,F[b].shape,'NaN',int(np.isnan(F[b]).sum()),'median %.4g'%np.nanmedian(F[b]))
np.savez(f't/m_{a:.4f}_{d:.4f}.npz',**F); yy,xx=np.mgrid[:n,:n]; ref=np.nansum([F[b]/np.nanstd(F[b]) for b in F if b in 'iz'],0)
# star mask from i and z (nebula has none there) plus g peaks
from numpy.lib.stride_tricks import sliding_window_view as sw
def sm(x,k=5): p=np.pad(np.nan_to_num(x),k//2,mode='edge'); return sw(p,(k,k)).mean((2,3))
i=sm(F['i']-np.nanmedian(F['i']),3); s=1.48*np.nanmedian(abs(i)); mask=i>4*s; m=mask.copy()
for _ in range(5): m|=np.roll(m,1,0)|np.roll(m,-1,0)|np.roll(m,1,1)|np.roll(m,-1,1)
def cen(x0,y0,r):
    g=sm(F['g']-np.nanmedian(F['g']),5)
    for _ in range(12):
        q=(np.hypot(xx-x0,yy-y0)<r*1.6/st)&~m; w=np.clip(g[q]-np.median(g[(np.hypot(xx-x0,yy-y0)>r*2/st)&(np.hypot(xx-x0,yy-y0)<r*4/st)&~m]),0,None); x1,y1=(w*xx[q]).sum()/w.sum(),(w*yy[q]).sum()/w.sum(); x0,y0=.5*x0+.5*x1,.5*y0+.5*y1
    return x0,y0
x0,y0=cen(n/2-.5,n/2-.5,rad); ra=a-(x0-(n/2-.5))*st/3600/np.cos(np.radians(d)); de=d+(y0-(n/2-.5))*st/3600; print('centre',round(ra,5),round(de,5)); R=np.hypot(xx-x0,yy-y0)*st
print('ring"  '+'  '.join(f'{b:>14s}' for b in F)); 
for r0,r1 in [(0,2),(2,4),(4,6),(6,8),(8,10),(10,13),(13,17),(17,22),(22,30)]:
    r0,r1=r0*rad/7,r1*rad/7; o=[]
    for b in F:
        sky=F[b][(R>rad*2.2)&(R<rad*5)&~m]; q=F[b][(R>=r0)&(R<r1)&~m]; q=q[np.isfinite(q)]; o.append(f'{np.median(q)-np.nanmedian(sky):8.3f}+-{1.25*np.std(q)/max(len(q),1)**.5:5.3f}' if len(q)>8 else '      -      ')
    print(f'{r0:4.1f}-{r1:4.1f} '+'  '.join(o))
