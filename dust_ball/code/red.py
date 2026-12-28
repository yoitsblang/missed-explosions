# are stars behind the disc redder? own aperture photometry on DECaPS g r i z (A9w_*, .262"/px). red.py <pre> <x0"> <y0"> <R">
import sys,numpy as np; from astropy.io import fits
pre,x0,y0,R=sys.argv[1],*map(float,sys.argv[2:5]); I={b:fits.getdata(f'{pre}_{b}.fits').astype(float) for b in 'griz'}; n=I['g'].shape[0]; ps=.1019*3600/n
from numpy.lib.stride_tricks import sliding_window_view as W
d=np.nan_to_num(I['z']); m=np.median(d); s=1.48*np.median(abs(d-m)); pk=np.zeros_like(d,bool); w=W(d,(7,7)); pk[3:-3,3:-3]=(d[3:-3,3:-3]>=w.max((2,3)))&(d[3:-3,3:-3]>m+8*s)
Y,X=np.nonzero(pk); print('stars',len(X)); yy,xx=np.mgrid[-14:15,-14:15]; rr=np.hypot(xx,yy); T=[]
for x,y in zip(X,Y):
    if not(15<x<n-16 and 15<y<n-16): continue
    f=[]
    for b in 'griz':
        c=I[b][y-14:y+15,x-14:x+15]; bg=np.nanmedian(c[(rr>7)&(rr<14)]); a=c[rr<=4]; f.append(np.nansum(a-bg)); 
        if b in'gr': e=1.48*np.nanmedian(abs(c[(rr>7)&(rr<14)]-bg))*50**.5; f.append(e)
    T.append(((x-(n-1)/2)*ps,(y-(n-1)/2)*ps,*f))
T=np.array(T); x,y,g,eg,r,er,i,z=T.T; q=np.hypot(x-x0,y-y0); ok=(z>0)&(i>0)&(g>4*eg)&(r>4*er)
zp=dict(g=21.35,r=21.64,i=21.54,z=21.52); G,Rr,Ii,Z=[zp[b]-2.5*np.log10(np.maximum(v,1e-9)) for b,v in zip('griz',(g,r,i,z))]
print('flux scale z mags',np.percentile(Z[ok],[5,50,95]).round(1))
for lo,hi in((15,17.5),(17.5,19),(19,20.5),(15,20.5)):
    print('z %.1f-%.1f'%(lo,hi)); 
    for a,b in((0,R*.8),(R*.8,R*1.1),(R*1.3,2.5*R),(2.5*R,150)):
        k=ok&(q>=a)&(q<b)&(Z>lo)&(Z<hi); A=np.pi*(b*b-a*a)
        if k.sum()>2: print('  %3.0f-%3.0f" n %4d per sq arcmin %.1f | g-z med %.2f +- %.2f  p10 %.2f p90 %.2f | r-z %.2f | i-z %.2f'%(a,b,k.sum(),k.sum()/A*3600,np.median((G-Z)[k]),1.25*(G-Z)[k].std()/k.sum()**.5,*np.percentile((G-Z)[k],[10,90]),np.median((Rr-Z)[k]),np.median((Ii-Z)[k])))
# permutation: random discs of the same size, all stars z 15-20.5: statistic = share of blue stars (g-z < blue limit = 35th percentile outside) and star count
k0=ok&(Z>15)&(Z<20.5); C=(G-Z); lim=np.percentile(C[k0&(q>40)],35); a=.8*R; rng=np.random.default_rng(2); S=[]
def st(cx,cy): k=k0&(np.hypot(x-cx,y-cy)<a); return k.sum(),(C[k]<lim).sum(),np.median(C[k]) if k.sum() else np.nan,np.percentile(C[k],20) if k.sum() else np.nan
o=st(x0,y0); 
while len(S)<20000:
    cx,cy=rng.uniform(-150,150,2)
    if np.hypot(cx-x0,cy-y0)>2*R: S.append(st(cx,cy))
S=np.array(S,float); print('inside: stars %d, bluer than %.2f: %d, median %.2f, p20 %.2f'%(o[0],lim,*o[1:])); print('random discs: stars %.1f, blue %.1f'%tuple(S[:,:2].mean(0)),'| share with as few blue',(S[:,1]<=o[1]).mean(),'| as few stars',(S[:,0]<=o[0]).mean(),'| p20 as red',np.mean(S[:,3]>=o[3]),'| both',np.mean((S[:,3]>=o[3])&(S[:,1]<=o[1])))
