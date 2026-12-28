# jwcut.py <prefix> : cut out all chosen galaxies of one Webb field while unpacking its F200W mosaic; coin-flipped with the second secret seed. Output jw/<prefix>.pkl
import sys,os,gzip,json,hashlib,time,pickle,numpy as np
from astropy.io import fits
P=sys.argv[1]; T0=time.time()
if not os.path.exists('secret_seed2.txt'): open('secret_seed2.txt','w').write(os.urandom(16).hex())
seed=open('secret_seed2.txt').read().strip(); coin=lambda s:hashlib.sha256((seed+s).encode()).digest()[0]&1
with fits.open(f'jw/{P}-fix_phot_apcorr.fits',memmap=True) as h:
    t=h[1].data; g=lambda c:np.array(t[c],float); ra,dec,r5,mag,kr=g('ra'),g('dec'),g('flux_radius')*.04,g('mag_auto'),g('kron_radius')
    f2=g('f200w_tot_1'); f7=g('f277w_tot_1') if 'f277w_tot_1' in t.names else f2*np.nan   # microjansky
    ids=np.array(t['id']); zs=g('z_spec') if 'z_spec' in t.names else ra*np.nan
zp=23.9
with np.errstate(all='ignore'): m2=zp-2.5*np.log10(f2); m7=zp-2.5*np.log10(f7)
# flux columns: checked against mag_auto below
ok=(r5>.20)&(r5<2.5)&((m2<25)|(m7<25)); print(P,'catalogue',len(ra),'chosen',ok.sum(),'median mag_auto-m2',np.nanmedian((mag-m2)[ok]).round(2),'star-like left out',((r5<=.2)&(mag<25)).sum(),flush=True)
O=[dict(name=f'{P}_{ids[i]}',ra=ra[i],dec=dec[i],r50=r5[i],mag=mag[i],m2=m2[i],z=zs[i],his=0) for i in np.where(ok)[0]]
if P.startswith('gds'):
    H=json.load(open('jw/his263.json')); cd=np.cos(np.radians(-27.8))
    for n,a,d in H:
        k=np.hypot((ra-a)*cd,dec-d); i=k.argmin(); hit=k[i]*3600<.5; O.append(dict(name=f'his_{n}',ra=a,dec=d,r50=r5[i] if hit else .45,mag=mag[i],m2=m2[i],z=zs[i],his=n,hit=bool(hit),cat=int(ids[i])))
G=gzip.open(f'jw/{P}-f200w-clear_drc_sci.fits.gz','rb'); b=b''
while b'END'+b' '*77 not in b: b+=G.read(2880)
hd=fits.Header.fromstring(b.decode('latin1')); nx,ny=hd['NAXIS1'],hd['NAXIS2']; CD=np.array([[hd['CD1_1'],hd.get('CD1_2',0)],[hd.get('CD2_1',0),hd['CD2_2']]]); dt=np.linalg.det(CD); s=abs(dt)**.5*3600; assert dt<0,'mirrored mosaic'; IC=np.linalg.inv(CD)   # det<0 = the sky as seen, any rotation
a0,d0=np.radians([hd['CRVAL1'],hd['CRVAL2']])
for o in O:
    a,d=np.radians([o['ra'],o['dec']]); D=np.sin(d0)*np.sin(d)+np.cos(d0)*np.cos(d)*np.cos(a-a0); xi=np.cos(d)*np.sin(a-a0)/D; et=(np.cos(d0)*np.sin(d)-np.sin(d0)*np.cos(d)*np.cos(a-a0))/D
    dx,dy=IC@np.degrees([xi,et]); o['x']=hd['CRPIX1']-1+dx; o['y']=hd['CRPIX2']-1+dy; o['hw']=int(round(np.clip(4.5*o['r50'],1.,4.)/s)); o['y0']=int(round(o['y']))-o['hw']; o['x0']=int(round(o['x']))-o['hw']
O=[o for o in O if o['x0']>=0 and o['x0']+2*o['hw']<nx and o['y0']>=0 and o['y0']+2*o['hw']<ny]; O.sort(key=lambda o:o['y0']); print('inside the mosaic',len(O),'pixel',round(s,4),nx,ny,flush=True)
A=[]; k=0; R=[]; q=lambda o:o['y0']+2*o['hw']; C=256
for y in range(0,ny,C):
    n=min(C,ny-y); B=np.frombuffer(G.read(n*nx*4),'>f4').reshape(n,nx)
    while k<len(O) and O[k]['y0']<y+n: o=O[k]; o['c']=np.zeros((2*o['hw'],2*o['hw']),'f4'); A.append(o); k+=1
    for o in A:
        a,e=max(y,o['y0']),min(y+n,q(o)); 
        if e>a: o['c'][a-o['y0']:e-o['y0']]=B[a-y:e-y,o['x0']:o['x0']+2*o['hw']]
    for o in [o for o in A if q(o)<=y+n]:
        c=o.pop('c'); c=np.nan_to_num(c); h=o['hw']; c=c.reshape(h,2,h,2).sum((1,3)) if s<.03 else c; bad=(c==0).mean(); o['bad']=float(bad)
        if bad<.05:
            ed=np.r_[c[:3].ravel(),c[-3:].ravel(),c[:,:3].ravel(),c[:,-3:].ravel()]; bg=np.median(ed); sg=1.4826*np.median(abs(ed-bg))+1e-9; o['sn']=float(np.percentile((c-bg)/sg,95)); z=np.arcsinh((c-bg)/(3*sg)); lo,hi=np.percentile(z,1),np.percentile(z,99.8); im=np.clip(255*(z-lo)/(hi-lo+1e-9),0,255).astype('u1')[::-1]   # north on top, east left = the sky as seen
            o['im']=im[:,::-1].copy() if coin(o['name']) else im.copy(); R.append(o)
    A=[o for o in A if q(o)>y+n]
pickle.dump(R,open(f'jw/{P}.pkl','wb')); print(P,'saved',len(R),round(time.time()-T0),'s',flush=True)
