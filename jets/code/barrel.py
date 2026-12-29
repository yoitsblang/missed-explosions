# 31 jets that point at us: distance from the center = travel time of the light, real photos
import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import csv,math,numpy as np; from PIL import Image,ImageDraw,ImageFont,ImageFilter
R=[r for r in csv.DictReader(open('jets.csv',encoding='utf8')) if 'limit' not in r['kind']]; S=2000; TOP=170; CX,CY=S//2,TOP+S//2-10; MX=7.55; U=(S/2-70)/MX; rad=74
A=np.array([math.radians(float(r['ra'])) for r in R]); D=np.array([float(r['light_travel_billion_years']) for r in R])*U
A0=np.linspace(0,2*np.pi,len(A),endpoint=False); o=np.argsort(A%(2*np.pi)); B=np.empty(len(A)); B[o]=A0; A=B; rng=np.random.default_rng(3)
def cost(A):               # photo on photo, and photo on somebody else's beam
    dt=(A[:,None]-A[None]+np.pi)%(2*np.pi)-np.pi; q=np.sqrt(D[:,None]**2+D[None]**2-2*D[:,None]*D[None]*np.cos(dt)); np.fill_diagonal(q,1e9); c=np.clip(2*rad+24-q,0,None).sum()/2
    n=np.where(np.cos(dt)>0,abs(np.sin(dt))*D[:,None],1e9); np.fill_diagonal(n,1e9); c+=(np.clip(rad+16-n,0,None)*(D[:,None]<D[None])).sum(); g=np.sort(A%(2*np.pi)); return c+.02*rad*np.clip(np.diff(np.r_[g,g[0]+2*np.pi])-.34,0,None).sum()*100
c=cost(A); T=60.
for k in range(60000):
    n=A.copy()
    if rng.random()<.35: i,j=rng.choice(len(A),2,replace=False); n[i],n[j]=n[j],n[i]
    else: n[rng.integers(len(A))]+=rng.normal(0,.12)
    e=cost(n)
    if e<c or rng.random()<np.exp((c-e)/T): A,c=n,e
    T=max(.05,T*.99985)
p=c
print('overlaps',round(p,1)); F=lambda s,b=False: ImageFont.truetype('C:/Windows/Fonts/'+('segoeuib.ttf' if b else 'segoeui.ttf'),s)
H=TOP+S+110; yy,xx=np.mgrid[0:H,0:S].astype('f4'); im=np.zeros((H,S,3),'f4'); im[:]=(11,13,18); rr=np.hypot(xx-CX,yy-CY); th=np.arctan2(CY-yy,xx-CX)
for a,d in zip(A,D):       # cone of light that opens toward us
    x0,y0=CX+math.cos(a)*d,CY-math.sin(a)*d; ux,uy=(CX-x0)/d,(CY-y0)/d; s=(xx-x0)*ux+(yy-y0)*uy; n=(xx-x0)*uy-(yy-y0)*ux; w=3+.035*np.clip(s,0,None); v=np.where((s>0)&(s<d),np.exp(-.5*(n/w)**2)*(3/w)**.55*(.35+.65*(1-s/d)),0); im+=v[...,None]*np.array([70,130,255],'f4')*.95
im+=np.exp(-.5*(rr/34)**2)[...,None]*np.array([255,225,170],'f4'); im=Image.fromarray(np.clip(im,0,255).astype('u1')); dr=ImageDraw.Draw(im,'RGBA')
def ring(g,t,c=(139,147,167,110),deg=0):
    r=g*U; [dr.arc([CX-r,CY-r,CX+r,CY+r],k,k+1.6,fill=c,width=2) for k in np.arange(0,360,3.2)]
ring(2,''); ring(4.54,'',(255,190,90,190)); ring(7,'')
for a,d,r in zip(A,D,R):
    x,y=CX+math.cos(a)*d,CY-math.sin(a)*d; p=Image.open('pic/'+r['fermi_name']+'.jpg').convert('RGB'); w=p.width; p=p.crop((w*.2,w*.2,w*.8,w*.8)).resize((2*rad,2*rad),Image.LANCZOS); m=Image.new('L',(4*rad,4*rad),0); ImageDraw.Draw(m).ellipse([2,2,4*rad-3,4*rad-3],fill=255); im.paste(p,(int(x-rad),int(y-rad)),m.resize((2*rad,2*rad),Image.LANCZOS)); dr.ellipse([x-rad,y-rad,x+rad,y+rad],outline=(120,165,255,230),width=2)
    t='%.1f'%float(r['light_travel_billion_years'])+('?' if r['kind']=='probable' else ''); b=dr.textbbox((0,0),t,font=F(25,True)); tw=b[2]-b[0]; dr.rounded_rectangle([x-tw/2-9,y+rad-20,x+tw/2+9,y+rad+14],9,fill=(11,13,18,225)); dr.text((x,y+rad-3),t,font=F(25,True),fill=(233,236,243),anchor='mm')
def lab(g,ang,t,c):
    a=math.radians(ang); x,y=CX+math.cos(a)*g*U,CY-math.sin(a)*g*U; b=dr.textbbox((0,0),t,font=F(27),align='center'); w,h=b[2]-b[0],b[3]-b[1]; dr.rounded_rectangle([x-w/2-10,y-h/2-10,x+w/2+10,y+h/2+12],10,fill=(11,13,18,235)); dr.multiline_text((x,y),t,font=F(27),fill=c,anchor='mm',align='center')
def free(g,w,h):
    best=None
    for q in range(0,360,2):
        a=math.radians(q); x,y=math.cos(a)*g*U,math.sin(a)*g*U; P=np.c_[np.cos(A)*D,np.sin(A)*D]; m=np.hypot(np.clip(abs(P[:,0]-x)-w/2,0,None),np.clip(abs(P[:,1]-y)-h/2,0,None)).min()-rad; dt=np.cos(A-a); n=np.where((dt>0)&(D>g*U),abs(np.sin(A-a))*g*U,1e9).min(); v=min(m,60)+min(n,90)*.6
        if best is None or v>best[0]: best=(v,q)
    return best[1]
L=[(2,free(2,200,40)),(4.54,free(4.54,250,80)),(7,free(7,200,40))]
for (g,q),t,c in zip(L,('2 billion years','4.5 billion years:\nthe Earth is born','7 billion years'),((160,168,188),(255,200,110),(160,168,188))): lab(g,q,t,c)
dr.text((CX,CY+62),'We are here',font=F(28,True),fill=(255,235,200),anchor='mm')
dr.text((70,48),'Looking down the barrel',font=F(74,True),fill=(233,236,243)); dr.text((72,146),'Black holes that fire a jet straight at us, now with a distance. The numbers are billions of years: how long the light was on its way.',font=F(31),fill=(150,158,178))
dr.text((72,H-70),'Photos: DESI Legacy Imaging Surveys. Light: DESI DR1, Sloan SDSS-V. Jets: Fermi. Only the distance from the center is real, the directions are not. ? = probable. Picture: Brandon Lang with AI',font=F(23),fill=(125,133,153))
im.save('REPO/jets/barrel.jpg',quality=90); print(im.size)
