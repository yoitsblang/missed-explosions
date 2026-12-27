# our own colour picture of a faint ring: g, r, i light; empty parts softly smoothed, bright parts sharp
import sys,numpy as np; from astropy.io import fits; from PIL import Image,ImageDraw,ImageFont
f,out,l1,l2,bar=sys.argv[1:6]; D=fits.getdata(f).astype(float); n=D.shape[1]; Y,X=np.mgrid[:n,:n]; c=(n-1)/2; R=np.hypot(X-c,Y-c)*.262; o=(R>38)&(R<50)
def sm(a,w):
    k=np.exp(-.5*(np.arange(-3*int(w+1),3*int(w+1)+1)/w)**2); k/=k.sum()
    for ax in (0,1): a=np.apply_along_axis(lambda v:np.convolve(np.pad(v,len(k)//2,'reflect'),k,'valid'),ax,a)
    return a
ch=[]
for k,g in ((2,.80),(1,1.0),(0,1.55)):
    a=D[k]-np.median(D[k][o]); ch.append(a*g)
I=sum(ch)/3; s=1.4826*np.median(abs(I[o]-np.median(I[o]))); w=np.clip((sm(I,1.2)/s-2.5)/5,0,1)
C=[sm(a,1.9)*(1-w)+sm(a,.55)*w for a in ch]; I=np.maximum(sum(C)/3,1e-6); Q=22; m=.0012; st=np.arcsinh(Q*np.maximum(I-m*.2,0)/.09)/np.arcsinh(Q*1.3)
rgb=np.stack([np.clip(a/I*st*.92,0,1) for a in C],-1); hi=rgb.max(-1,keepdims=True); im=Image.fromarray((np.flipud(rgb)**.85*255).astype('uint8')).resize((1400,1400),3)
W=Image.new('RGB',(1400,1540),(8,10,16)); W.paste(im,(0,0)); d=ImageDraw.Draw(W); F=lambda z:ImageFont.truetype('segoeui.ttf',z)
d.text((40,1412),l1,font=F(40),fill=(240,240,245)); d.text((40,1470),l2,font=F(27),fill=(165,170,185))
W.save(out)
