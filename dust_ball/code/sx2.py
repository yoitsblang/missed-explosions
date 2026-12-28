# SPHEREx aperture spectrum for one place and for empty circles, rules S1. sx2.py name ra dec -> sxb/<name>.json
import sys,glob,json,warnings,math,numpy as np; warnings.simplefilter('ignore'); import logging; logging.disable(logging.CRITICAL)
from astropy.io import fits; from astropy.wcs import WCS
sys.path.insert(0,'.'); from viz import viz
name,ra,dec=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]); cd=math.cos(math.radians(dec))
G=viz('I/355/gaiadr3',ra,dec,420,'RA_ICRS,DE_ICRS,Gmag'); W=viz('II/328/allwise',ra,dec,420,'RAJ2000,DEJ2000,W1mag')
num=lambda s: float(s) if s else 99
st=[(num(r[0]),num(r[1])) for r in G if num(r[2])<17.5]+[(num(r[0]),num(r[1])) for r in W if num(r[2])<14.5]
sx=np.array([(a-ra)*cd*3600 for a,d in st]); sy=np.array([(d-dec)*3600 for a,d in st]); print(name,'stars masked',len(st))
C=[(0,0)]+[(r*math.cos(math.radians(p)),r*math.sin(math.radians(p))) for r,n,o in((130,8,0),(200,12,10),(265,16,5)) for p in np.arange(n)*360/n+o]
BAD=sum(1<<b for b in (0,1,2,6,7,9,10,11,14,15,17,19,20,22,23,24,25,26,27))   # transient, overflow, sur_error, nonfunc, dichroic, missing, hot, cold, persistence, outlier ... (source bit 21 not used)
out=[]
for f in sorted(glob.glob(f'sxb/{name}/*.fits')):
    h=fits.open(f); im=h['IMAGE'].data.astype(float); fl=h['FLAGS'].data; w=WCS(h['IMAGE'].header); ny,nx=im.shape; Y,X=np.mgrid[:ny,:nx]
    a,d=w.celestial.all_pix2world(X,Y,0); x=((a-ra+180)%360-180)*cd*3600; y=(d-dec)*3600; ok=np.isfinite(im)&((fl&BAD)==0)
    for u,v in zip(sx,sy): ok&=~(((x-u)**2+(y-v)**2)<81)
    try: lam=WCS(h['IMAGE'].header,fobj=h,key='W').pixel_to_world_values(X.ravel(),Y.ravel())[0].reshape(ny,nx)
    except Exception as e: print(f[-30:],'no wave',repr(e)[:80]); continue
    row=[]
    for u,v in C:
        r=np.hypot(x-u,y-v); i=ok&(r<28); o=ok&(r>45)&(r<85); 
        if i.sum()<25 or o.sum()<120 or (r<28).sum()<55: row.append(None); continue
        s=im[o]; m=np.median(s); s=s[abs(s-m)<4*1.4826*np.median(abs(s-m))]; q=im[i]; mq=np.median(q); q=q[abs(q-mq)<4*1.4826*np.median(abs(q-mq))]; row.append([float(lam[r<28].mean()),float(q.mean()-s.mean()),float(math.hypot(q.std()/len(q)**.5,s.std()/len(s)**.5)),int(len(q))])
    out.append(row)
json.dump(dict(C=C,rows=out),open(f'sxb/{name}.json','w'))
n=[r[0] for r in out if r[0]]; print(name,len(out),'pictures, middle usable',len(n),'typical error %.4f MJy/sr'%np.median([q[2] for q in n]),'wavelengths',sorted(round(q[0],2) for q in n)[::4])
