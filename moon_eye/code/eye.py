import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import pickle,datetime as dt,numpy as np,sys; from PIL import Image,ImageDraw,ImageFont; from scipy.ndimage import gaussian_filter
D=pickle.load(open('DATA/tns.pkl','rb')); a=dt.date(2016,1,1).toordinal(); b=dt.date(2026,12,20).toordinal(); T=[]; M=[]
for r in D:
    try: d=dt.date.fromisoformat(r[5][:10]).toordinal(); m=float(r[6])
    except Exception: continue
    if a<=d<=b: T.append(d); M.append(m)
T=np.array(T,float); M=np.array(M); rng=np.random.default_rng(3); T+=.5+rng.normal(0,.55,len(T)); N=len(T)
SYN=29.530589; P=12*SYN; NM=dt.date(2015,12,11).toordinal()+.44+.0   # new moon 11 Dec 2015 10:29 UT
S=3000; C=S/2; Rm=1330.; R0=250.; turns=(b+1-NM)/P; W=(Rm-R0)/turns
x=(T-NM)/P; th=2*np.pi*(x%1); k=np.floor(x); r=R0+W*(x+ np.clip(rng.normal(0,.36,N),-1,1))
X=C+r*np.sin(th); Y=C-r*np.cos(th)
im=np.zeros((S,S,3)); bright=np.clip((21.5-M)/5,0,1)
# colour by brightness at discovery: faint violet/blue, middle rose, bright gold
stops=np.array([[84,72,255],[196,64,220],[255,92,120],[255,170,60],[255,236,170]],float)/255; q=np.clip(bright*1.05,0,.999)*4; i0=q.astype(int); fr=(q-i0)[:,None]; col=stops[i0]*(1-fr)+stops[np.minimum(i0+1,4)]*fr; amp=.55+1.1*bright
xi,yi=X.astype(int),Y.astype(int); ok=(xi>1)&(xi<S-2)&(yi>1)&(yi<S-2)
for c in range(3): np.add.at(im[...,c],(yi[ok],xi[ok]),col[ok,c]*amp[ok])
sm=np.stack([gaussian_filter(im[...,c],1.05) for c in range(3)],-1)*7.2; gl=np.stack([gaussian_filter(im[...,c],8) for c in range(3)],-1)*24; big=np.stack([gaussian_filter(im[...,c],34) for c in range(3)],-1)*12
o=1-np.exp(-(sm+gl*.62+big*.42)); bg=np.array([6,7,14])/255; o=np.clip(bg+o*(1-bg),0,1)
H=3560; full=np.ones((H,S,3))*bg; full[300:300+S]=np.maximum(full[300:300+S],o); im2=Image.fromarray((np.clip(full,0,1)*255).astype('u1')); d=ImageDraw.Draw(im2)
F=lambda s,b=0:ImageFont.truetype('C:/Windows/Fonts/'+('segoeuib.ttf' if b else 'segoeui.ttf'),s)
cy=300+C
for j in range(12):
    t0=2*np.pi*(j+.5)/12; t1=2*np.pi*j/12; Rr=Rm+75
    for t,full_ in((t0,1),(t1,0)):
        X0,Y0=C+Rr*np.sin(t),cy-Rr*np.cos(t); q=26 if full_ else 20
        if full_: d.ellipse([X0-q,Y0-q,X0+q,Y0+q],fill=(244,240,222)); d.ellipse([X0-12,Y0-10,X0-2,Y0],fill=(214,208,188)); d.ellipse([X0+3,Y0+2,X0+14,Y0+13],fill=(214,208,188))
        else: d.ellipse([X0-q,Y0-q,X0+q,Y0+q],outline=(110,112,134),width=4)
def ctr(y,s,f,c): d.text((C-d.textlength(s,font=f)/2,y),s,font=f,fill=c)
ctr(46,'The eye that the Moon drew',F(112,1),(255,255,255))
ctr(192,f'Each of the {N:,} dots is a new light found in the sky since 2016, most of them probably exploding stars.',F(50),(196,202,218))
ctr(cy-86,'2016',F(56,1),(150,156,178)); ctr(cy-8,'time runs',F(40),(120,126,148)); ctr(cy+40,'outward',F(40),(120,126,148))
xe=(b+1-NM)/P; te=2*np.pi*(xe%1)+.035; Re=R0+W*xe+150; d.text((C+Re*np.sin(te)-20,cy-Re*np.cos(te)-10),'2026',font=F(50,1),fill=(150,156,178))
yb=300+S-10
ctr(yb,'The spiral makes one turn in twelve Moons. The dark rays are the full Moons:',F(50),(226,230,240)); ctr(yb+66,'their light floods the sky and hides everything faint.',F(50),(226,230,240))
ctr(yb+168,'Data: Transient Name Server (IAU), discoveries 1 January 2016 to 20 December 2026. Gold dots are bright, violet dots faint. Picture: Brandon Lang with Claude, an AI by Anthropic.',F(34),(118,124,146))
im2.save('DATA/eye_full.png'); im2.resize((1500,1780),Image.LANCZOS).save('DATA/eye.png'); print(N,turns)
