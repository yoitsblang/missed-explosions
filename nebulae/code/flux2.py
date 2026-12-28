# python flux2.py ra dec rad" [name]: like flux.py, but medians, star mask from all four filters together, star in the middle left out, matched empty places. the strict test gas or galaxy.
import sys,io,urllib.request,urllib.parse,numpy as np,time,csv,re; from astropy.io import fits
src=open('flux.py',encoding='utf8').read(); exec(src[:src.index("def val(")])
T=sum(np.clip(sharp(F[b])/(1.48*np.nanmedian(abs(sharp(F[b])))),-5,60) for b in 'griz')/2; m=~grow(T>4.5,2); print('  sky left after star mask %.2f'%m.mean())
def val(x,cx,cy):
    q=np.hypot(xx-cx,yy-cy)*st; i=(q<rad)&(q>2)&m; k=(q>rad*1.5)&(q<rad*3)&m
    return (np.nan,)*2 if i.sum()<.4*np.pi*(rad/st)**2 or k.sum()<.45*np.pi*((3*rad)**2-(1.5*rad)**2)/st**2 else (np.median(x[i])-np.median(x[k]),i.sum())
C=[]; 
while len(C)<600:
    c=rng.uniform(60,n-60,2)
    if np.hypot(*(c-n/2))*st>rad*4: C.append(c)
W={b:np.array([val(F[b],*c)[0] for c in C]) for b in 'griz'}; k={b:np.pi*(rad/st)**2*10**(-.4*(ZP[b]-23.9)) for b in 'griz'}; fl={}
for b in 'griz':
    v=val(F[b],n/2-.5,n/2-.5)[0]*k[b]; w=W[b][np.isfinite(W[b])]*k[b]; e=1.48*np.median(abs(w-np.median(w))); fl[b]=(v-np.median(w),e); print(f'  {b}: {fl[b][0]:7.2f} +- {e:5.2f} uJy {fl[b][0]/e:6.1f} sigma, {len(w)} empty places, higher {int((w>=v).sum())}')
g,eg=fl['g']
for b in 'riz': R=fl[b][0]/g; print(f'  {b}/g = {R:.2f} +- {np.hypot(fl[b][1]/g,R*eg/g):.2f}')
iz=np.array([fl['i'][0],fl['z'][0]])
for nme,t in (('blue galaxy like A20',(1.69,1.83)),('very blue dwarf',(1.2,1.25)),('gas without i,z',(0,0))): print(f'  against {nme}: chi2 {sum(((fl[b][0]-x*g)/np.hypot(fl[b][1],x*eg))**2 for b,x in zip("iz",t)):.1f} for 2')
