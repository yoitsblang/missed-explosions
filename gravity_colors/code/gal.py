import numpy as np, json
from astropy.io import fits
from astropy.wcs import WCS
G=sorted(json.load(open('g4.json'))['Q0957+561'],key=lambda x:float(x['phot_g_mean_mag']))
for b in ('f555w','f814w'):
    H=fits.open(f'hst_{b}.fits'); k=[i for i,x in enumerate(H) if x.data is not None and x.data.ndim==2][0]
    d=np.nan_to_num(H[k].data.astype(float)); w=WCS(H[k].header); ps=abs(w.pixel_scale_matrix[1,1])*3600
    P=[w.all_world2pix([[float(g['ra']),float(g['dec'])]],0)[0] for g in G]
    x,y=[int(round(v)) for v in P[0]]; c=d[y-60:y+90,x-60:x+60]; print(b,d.shape,'pix',round(ps,4),'B,A',P,'max',c.max(),'med',np.median(c))
    # recentre on brightest pixel near B
    yy,xx=np.mgrid[:c.shape[0],:c.shape[1]]
    np.save(f'hst_{b}.npy',c)
    iy,ix=np.unravel_index(np.argmax(c),c.shape); print('peak',ix,iy,'expected',60,60)
