# rules S2: small-aperture spectrum of a galaxy from SPHEREx cutouts. gz.py name ra dec -> sxb/<name>_s.json [[lam,flux_mJy,err,band]]
import sys,glob,json,warnings,math,numpy as np; warnings.simplefilter('ignore'); import logging; logging.disable(logging.CRITICAL)
from astropy.io import fits; from astropy.wcs import WCS; import time
sys.path.insert(0,'F:/Clusters/nova/edge'); from viz import viz
name,ra,dec=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]); cd=math.cos(math.radians(dec)); num=lambda s: float(s) if s else 99
for k in range(4):
    try: G=viz('I/355/gaiadr3',ra,dec,110,'RA_ICRS,DE_ICRS,Gmag'); W=viz('II/328/allwise',ra,dec,110,'RAJ2000,DEJ2000,W1mag'); break
    except Exception as e: time.sleep(10)
g0=[(num(r[0]),num(r[1])) for r in G if num(r[2])<17.5]; st=g0+[(num(r[0]),num(r[1])) for r in W if num(r[2])<14.5 and (math.hypot((num(r[0])-ra)*cd,num(r[1])-dec)*3600>22 or any(math.hypot((num(r[0])-p)*cd,num(r[1])-q)*3600<4 for p,q in g0))]   # a WISE source inside the galaxy without a Gaia star is a piece of the galaxy
st=[((a-ra)*cd*3600,(d-dec)*3600) for a,d in st]; near=[s for s in st if math.hypot(*s)<22]; st=[s for s in st if math.hypot(*s)>5]
BAD=sum(1<<b for b in (0,1,2,6,7,9,10,11,14,15,17,19,20,22,23,24,25,26,27)); out=[]; lost=0
for f in sorted(glob.glob(f'F:/Clusters/nova/settle/sxb/{name}/*.fits')):
    h=fits.open(f); im=h['IMAGE'].data.astype(float); fl=h['FLAGS'].data; H=h['IMAGE'].header; w=WCS(H); ny,nx=im.shape
    px,py=w.celestial.all_world2pix([[ra,dec]],0)[0]; x0,y0=int(px),int(py)
    if not(8<px<nx-9 and 8<py<ny-9): lost+=1; continue
    s=np.s_[max(0,y0-15):y0+16,max(0,x0-15):x0+16]; Y,X=np.mgrid[:ny,:nx]; X=X[s];Y=Y[s]; a,d=w.celestial.all_pix2world(X,Y,0); x=((a-ra+180)%360-180)*cd*3600; y=(d-dec)*3600; I=im[s]; ok=np.isfinite(I)&((fl[s]&BAD)==0)
    for u,v in st: ok&=~(((x-u)**2+(y-v)**2)<81)
    r=np.hypot(x,y); o=ok&(r>40)&(r<75); i=r<15.5; g=i&ok
    if o.sum()<60 or g.sum()<.8*i.sum(): lost+=1; continue
    q=I[o]; m=np.median(q); q=q[abs(q-m)<4*1.4826*np.median(abs(q-m))]; sky=np.mean(q); sd=q.std(); lam=WCS(H,fobj=h,key='W').pixel_to_world_values(px,py)[0]
    om=(6.15/206264.8)**2; fx=(np.mean(I[g])-sky)*math.pi*15.5**2/206264.8**2*1e9; er=sd*math.hypot(1/g.sum()**.5,1/len(q)**.5)*math.pi*15.5**2/206264.8**2*1e9
    out.append((float(lam),float(fx),float(er),f[-6]))
json.dump(sorted(out),open(f'sxb/{name}_s.json','w')); a=np.array([x[:3] for x in sorted(out)]); print(name,len(out),'values, lost',lost,'stars inside 22":',[tuple(round(z) for z in s) for s in near if math.hypot(*s)>5],'median S/N',round(float(np.median(a[:,1]/a[:,2])),1))
for lo,hi in ((.75,1),(1,1.25),(1.25,1.6),(1.6,2),(2,2.4),(2.4,3),(3,3.8)): i=(a[:,0]>=lo)&(a[:,0]<hi); print(f'  {lo}-{hi}: {np.median(a[i,1]):.2f} mJy +- {np.median(a[i,2]):.2f}, scatter of neighbours {1.4826*np.median(abs(np.diff(a[i,1])-np.median(np.diff(a[i,1]))))/1.41:.2f} n {i.sum()}')
