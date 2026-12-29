# every quasar one thin strip of its own light, sorted by distance
import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import json,numpy as np,fit; from PIL import Image,ImageDraw,ImageFont; from scipy.ndimage import gaussian_filter1d,percentile_filter
A=json.load(open('rows.json'))+json.load(open('rows2.json')); bad={1,71,376,424,131}; R=[r for r in A if r['z'] and r['s']=='s' and not r['desi_ok'] and not r['right'] and r['n'] not in bad and r.get('kind','q')=='q']; [r.update(z=1.657) for r in R if r["n"]==137]; R.sort(key=lambda r:r["z"]); print(len(R))
X=10**fit.G; W,H1=1700,6; xs=np.linspace(3650,9750,W)
stops=[(3650,(92,40,190)),(4100,(88,60,235)),(4600,(40,120,255)),(4950,(0,200,235)),(5250,(40,220,120)),(5600,(170,230,50)),(5850,(255,220,40)),(6150,(255,150,30)),(6600,(255,70,40)),(7300,(225,30,60)),(8300,(185,25,95)),(9750,(140,30,130))]
P=np.array([[np.interp(x,[s[0] for s in stops],[s[1][c] for s in stops]) for c in range(3)] for x in xs])
rows=[]
for r in R:
    f,w=fit.spec(r['t']); m=w>0; g=np.interp(xs,X[m],f[m]); g=gaussian_filter1d(g,2.2); n=g.size; c=percentile_filter(g,88,size=520,mode='nearest'); c=gaussian_filter1d(c,160,mode='nearest'); v=np.clip(g/np.maximum(c,1e-3),0,1.6); rows.append(v)
V=np.array(rows); B=np.clip(V,0,1)**1.9; im=B[...,None]*P[None]; hi=np.clip(V-1.0,0,.6)/.6; im=im+(255-im)*(hi[...,None]**.8)*.75; im=np.repeat(im,H1,0); im=np.clip(im,0,255).astype('u1'); np.save('strip.npy',im); Image.fromarray(im).save('sh/strip0.png'); print(im.shape)
def panel(order,W2,H2):
    V2=V[order]; i=np.linspace(0,V.shape[1]-1,W2); v=np.array([np.interp(i,np.arange(V.shape[1]),q) for q in V2]); P2=np.array([[np.interp(k,np.arange(W),P[:,c]) for c in range(3)] for k in i]); B=np.clip(v,0,1)**1.9; a=B[...,None]*P2[None]; h=np.clip(v-1.0,0,.6)/.6; a=a+(255-a)*(h[...,None]**.8)*.75; j=np.clip((np.arange(H2)/H2*len(V2)).astype(int),0,len(V2)-1); return Image.fromarray(np.clip(a[j],0,255).astype('u1'))
F=lambda s,b=0:ImageFont.truetype('C:/Windows/Fonts/'+('segoeuib.ttf' if b else 'segoeui.ttf'),s)
def two(out):
    Wp,Hp=1120,1296; im=Image.new('RGB',(2*Wp+230,Hp+330),(11,13,18)); d=ImageDraw.Draw(im); zd=np.array([r['desi'] for r in R]); od=np.argsort(zd); om=np.arange(len(R)); N=len(R)
    d.text((70,26),f"The same {N} quasars, sorted twice by distance",font=F(46,1),fill=(240,242,248))
    d.text((70,88),"Every row is the light of one quasar, spread into its colours. Bright glows and dark gaps shift to the red with distance, so in the right order they form lines.",font=F(24),fill=(170,178,195))
    for k,(o,t,c) in enumerate(((od,"sorted by the distance in DESI's public table",(255,140,120)),(om,"sorted by the distance read from the light itself",(130,230,170)))):
        x0=70+k*(Wp+90); y0=182; im.paste(panel(o,Wp,Hp),(x0,y0)); d.text((x0,y0-42),t,font=F(27,1),fill=c)
        for l in range(400,951,100): x=x0+(l*10-3650)/(9750-3650)*Wp; d.line([x,y0+Hp,x,y0+Hp+8],fill=(150,156,170)); s=f"{l} nm"; d.text((x-d.textlength(s,font=F(20))/2,y0+Hp+12),s,font=F(20),fill=(150,156,170))
        d.text((x0+4,y0+Hp+44),"violet",font=F(20),fill=(150,140,235)); s="infrared"; d.text((x0+Wp-d.textlength(s,font=F(20)),y0+Hp+44),s,font=F(20),fill=(205,95,160))
    x0=70+Wp+90; z=np.array([r['z'] for r in R])
    def lab(l,zz,s,dx,dy):
        i=np.searchsorted(z,zz); x=x0+(l*(1+zz)-3650)/(9750-3650)*Wp; y=182+i/N*Hp; w=d.textlength(s,font=F(22,1)); d.rounded_rectangle([x+dx-8,y+dy-3,x+dx+w+8,y+dy+29],7,fill=(11,13,18)); d.text((x+dx,y+dy-1),s,font=F(22,1),fill=(245,245,250)); xe=x+dx-8 if dx>0 else x+dx+w+8; d.line([x+(9 if dx>0 else -9),y,xe,y+dy+13],fill=(245,245,250),width=2)
    lab(2800,1.62,'magnesium',46,-62); lab(1909,1.72,'carbon',40,-58); lab(4862,.80,'hydrogen',-170,30)
    s="near"; d.text((x0-14-d.textlength(s,font=F(20)),184),s,font=F(20),fill=(170,178,195)); s="far"; d.text((x0-14-d.textlength(s,font=F(20)),182+Hp-30),s,font=F(20),fill=(170,178,195))
    d.text((70,Hp+262),"Spectra: DESI Data Release 1 (CC BY 4.0). Reading and picture: Brandon Lang with Claude, an AI by Anthropic, 29 December 2026. Not peer reviewed.",font=F(20),fill=(130,136,150)); im.save(out); print(im.size)
two('sh/two_ways.png')
