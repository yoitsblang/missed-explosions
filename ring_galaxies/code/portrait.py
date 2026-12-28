import urllib.request,io,sys; from PIL import Image,ImageDraw,ImageFont,ImageFilter; import numpy as np
n,a,d,ps=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]); S=600
b=None
for lay in('ls-dr11-south','ls-dr10'):
    try: b=open(n+'.fits','rb').read() if __import__('os').path.exists(n+'.fits') else urllib.request.urlopen(urllib.request.Request(f'https://www.legacysurvey.org/viewer/fits-cutout?ra={a}&dec={d}&layer={lay}&pixscale={ps}&size={S}&bands=griz',headers={'User-Agent':'research script'}),timeout=90).read(); open(n+'.fits','wb').write(b); print(lay,len(b)); break
    except Exception as e: print(lay,repr(e)[:80])
from astropy.io import fits
h=fits.open(n+'.fits'); D=h[0].data.astype(float); print(D.shape,h[0].header.get('BANDS')); bs=h[0].header.get('BANDS') or 'griz'; g,r,z=(D[bs.index(x)] if x in bs else None for x in 'grz'); i=D[bs.index('i')] if 'i' in bs else None
if z is None or not np.any(z): z=i
def box(x,k):
    if not k: return x
    m=int(4*k)+1; w=np.exp(-.5*(np.arange(-m,m+1)/k)**2); w/=w.sum(); y=np.apply_along_axis(lambda v:np.convolve(v,w,'same'),0,x); return np.apply_along_axis(lambda v:np.convolve(v,w,'same'),1,y)
def rgb(k,sc,Q,gain):
    C=[]
    for x,w in((z,1.0),(r,1.35),(g,2.1)): y=x-np.median(x); C.append(box(y,k)*w)
    C=np.array(C); I=C.mean(0); I=np.maximum(I,1e-9); f=np.arcsinh(I*Q/sc)/np.arcsinh(Q); return (np.clip(np.moveaxis(C/I*f*gain,0,2),0,1)*255).astype('uint8')
A=Image.fromarray(rgb(0,1.2*(ps/.2)**2*.5,12,1.0)[::-1]); B=Image.fromarray(rgb(1.6,.05*(ps/.2)**2,3,.9)[::-1]); W=Image.new('RGB',(2*S+6,S),(255,255,255)); W.paste(A,(0,0)); W.paste(B,(S+6,0)); W.save(n+'.png'); print('ok')
