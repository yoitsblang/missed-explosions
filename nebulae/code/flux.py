# python flux.py ra dec rad" [name]: colours of a disc in AB magnitudes, zero points from Gaia DR3 stars in the same pictures (DR3 -> SDSS polynomials), errors from 300 empty places. gas: no light in i and z.
import sys,io,urllib.request,urllib.parse,numpy as np,time,csv; from astropy.io import fits
a,d,rad=map(float,sys.argv[1:4]); nm=sys.argv[4] if len(sys.argv)>4 else ''; st=.5; n=900; rng=np.random.default_rng(5); yy,xx=np.mgrid[:n,:n]
UA={'User-Agent':'research script'}
def get(u,t=120):
    for k in range(4):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=t).read()
        except Exception as e: er=str(e)[:80]; time.sleep(4)
    raise SystemExit('no answer '+u[:60]+er)
F={b:fits.open(io.BytesIO(get('https://alasky.cds.unistra.fr/hips-image-services/hips2fits?'+urllib.parse.urlencode(dict(hips='CDS/P/DECaPS/DR2/'+b,width=n,height=n,fov=n*st/3600,projection='TAN',ra=a,dec=d,format='fits')))))[0].data.astype(float) for b in 'griz'}
Q=f"SELECT ra,dec,phot_g_mean_mag,bp_rp FROM gaiadr3.gaia_source WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{a},{d},0.06)) AND phot_g_mean_mag BETWEEN 17 AND 19.6 AND bp_rp BETWEEN 0.4 AND 1.7 AND phot_bp_rp_excess_factor<1.6"
u='https://gea.esac.esa.int/tap-server/tap/sync?'+urllib.parse.urlencode(dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=Q)); G=[[float(x) for x in r.values()] for r in csv.DictReader(io.StringIO(get(u).decode()))]
P=dict(g=(.2199,-.6365,-.1548,.0064),r=(-.09837,.08592,.1907,-.1701,.02263),i=(-.293,.6404,-.09609,-.002104),z=(-.4619,.8992,-.08271,.005029)); ZP={}; o=[]
for b in 'griz':
    z=[]
    for ra,de,G_,c in G:
        x=(n/2-.5)-(ra-a)*np.cos(np.radians(d))*3600/st; y=(n/2-.5)+(de-d)*3600/st
        if not(20<x<n-20 and 20<y<n-20): continue
        q=np.hypot(xx-x,yy-y)*st if 0 else None; X,Y=int(x),int(y); s=F[b][Y-18:Y+19,X-18:X+19]; r=np.hypot(xx[Y-18:Y+19,X-18:X+19]-x,yy[Y-18:Y+19,X-18:X+19]-y)*st; f=np.nansum(s[r<2.5]-np.nanmedian(s[(r>5)&(r<9)]))
        if f>0: z.append(G_-sum(p*c**k for k,p in enumerate(P[b]))+2.5*np.log10(f))
    z=np.array(z); ZP[b]=np.median(z); o.append(f'{b} {np.median(z):.2f}+-{1.48*np.median(abs(z-np.median(z))):.2f}')
print(nm,a,d,'zero points from',len(z),'stars:',' '.join(o))
def grow(m,k):
    for _ in range(k): m=m|np.roll(m,1,0)|np.roll(m,-1,0)|np.roll(m,1,1)|np.roll(m,-1,1)
    return m
# star mask from sharp light only (picture minus its own 5" median floor), so that a smooth centre of a galaxy stays in
from numpy.lib.stride_tricks import sliding_window_view as sw
def sharp(x): 
    p=np.pad(np.nan_to_num(x),5,mode='edge'); return x-np.median(sw(p,(11,11)).reshape(n,n,-1)[...,::4],2)
S=sharp(F['r']); s=1.48*np.nanmedian(abs(S)); m=~grow(S>7*s,2)
def val(x,cx,cy):
    q=np.hypot(xx-cx,yy-cy)*st; i=(q<rad)&m; k=(q>rad*1.8)&(q<rad*3.2)&m
    return np.nan if i.sum()<.4*np.pi*(rad/st)**2 or k.sum()<80 else np.nanmean(x[i])-np.nanmedian(x[k])
C=[]
while len(C)<300:
    c=rng.uniform(60,n-60,2)
    if np.hypot(*(c-n/2))*st>rad*4: C.append(c)
fl={}
for b in 'griz':
    v=val(F[b],n/2-.5,n/2-.5); w=np.array([val(F[b],*c) for c in C]); w=w[np.isfinite(w)]; w=w-np.median(w); e=1.48*np.median(abs(w)); k=np.pi*(rad/st)**2*10**(-.4*(ZP[b]-23.9)); fl[b]=(v*k,e*k)
    print(f'  {b}: {v*k:7.2f} +- {e*k:5.2f} uJy  {v/e:5.1f} sigma   '+(f'{23.9-2.5*np.log10(v*k):.2f} mag' if v>2*e else f'fainter than {23.9-2.5*np.log10((max(v,0)+2*e)*k):.2f}'))
g=fl['g'][0]; print('  light compared with g:  '+'  '.join(f"{b}/g {fl[b][0]/g:.2f}+-{fl[b][1]/g:.2f}" for b in 'riz'),' (galaxy: i/g 1.2 to 3, z/g 1.3 to 4; gas: near 0)')
