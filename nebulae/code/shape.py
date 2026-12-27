# is the glow a round closed island? shape(ra,dec,R) -> dict(area radius", rmax", q axis ratio, fill, snr)
import sys,math,json,numpy as np; sys.path.insert(0,'.'); import neb,hips; from scipy import ndimage as nd
def shape(a,d,R,step=.8):
    h=max(70,min(R*4.5,140)); c,m=hips.cut(a,d,half=h,step=step,o=9); f=c.astype(np.float32); n=len(f)//2; yy,xx=np.mgrid[-n:n+1,-n:n+1]; q=np.hypot(yy,xx)*step; I=f.mean(2)
    if m[q<R*2.5].mean()<.97: return None
    pk=nd.maximum_filter(I,5); bgI=np.median(I[m]); s0=1.48*np.median(abs(I[m]-bgI)); st=nd.gaussian_filter(I,1.)-nd.gaussian_filter(I,5.)>max(3*s0*.45,7); st=nd.binary_dilation(st,iterations=2)|nd.binary_dilation(I>200,iterations=5); w=(m&~st).astype(np.float32)
    best=None
    for ch in (2,1):
        k=float(np.median((f[...,ch]/np.maximum(f[...,0],3))[(w>0)])); E=(f[...,ch]-min(k,2.5)*f[...,0])*w; sg=max(1.2,R/step*.18); W=nd.gaussian_filter(w,sg); G=np.where(W>.12,nd.gaussian_filter(E,sg)/np.maximum(W,.02),0); far=(q>R*1.9)&(W>.12)
        if far.sum()<400: continue
        b=np.median(G[far]); s=1.48*np.median(abs(G[far]-b)); G=G-b; i=(q<R*.7)&(W>.12)
        if i.sum()<8: continue
        am=float(np.median(G[i])); 
        if am<=0: continue
        L,nn=nd.label((G>.5*am)); lab=np.bincount(L[i]); lab[0]=0; j=int(lab.argmax())
        if lab.max()==0: continue
        C=L==j; y,x=yy[C]*step,xx[C]*step; cy,cx=y.mean(),x.mean(); r=np.hypot(y-cy,x-cx); ev=np.linalg.eigvalsh(np.cov(np.vstack([x,y]))+np.eye(2)*.1); A=C.sum()*step**2; edge=bool((C&(q>h*.92)).any()); far2=float(np.percentile(G[far],99)/am)
        z=dict(ch='gb'[ch==2],amp=round(am,1),snr=round(float(am/max(s,.1)),1),ra_=round(math.sqrt(A/math.pi),1),rm=round(float(np.percentile(r,98)),1),q=round(float((ev[0]/ev[1])**.5),2),fill=round(float(A/(math.pi*np.percentile(r,98)**2)),2),off=round(float(math.hypot(cy,cx)),1),edge=edge,f99=round(far2,2))
        if best is None or z['snr']>best['snr']: best=z
    return best
isl=lambda z,R: bool(z) and not z['edge'] and z['q']>=.55 and z['fill']>=.55 and z['rm']<max(2.4*R,16) and z['snr']>=3 and z['f99']<1.
if __name__=='__main__':
    K=[k for k in json.load(open('known.json')) if 5<abs(k[5])<10.2 and 14<=k[3]<=90 and k[2]<-25 and 236<k[4]<346]; n=0
    for k in K:
        R=max(7.7,min(k[3]/2,30)); z=shape(k[1],k[2],R); g=isl(z,R); n+=g
        if not g: print(k[0],k[3],z)
    print('known',len(K),'island',n); z=shape(109.77347,-30.30625,7.7); print('N1',z,isl(z,7.7)); U=json.load(open('scan/n5_keep.json')); P=[]
    for i,u in enumerate(U):
        z=shape(u['ra'],u['dec'],u['R']); 
        if isl(z,u['R']): u['sh']=z; P.append(u)
    print('spots',len(U),'island',len(P)); json.dump(P,open('t/isl.json','w'))
    from PIL import Image,ImageDraw
    m=10; T=180; P=P[:80]; im=Image.new('RGB',(m*(T+4),(len(P)+m-1)//m*(T+4))); d=ImageDraw.Draw(im)
    for i,r in enumerate(P): im.paste(Image.fromarray(hips.cut(r['ra'],r['dec'],half=60,step=.67,o=9)[0]).resize((T,T)),(i%m*(T+4),i//m*(T+4))); d.text((i%m*(T+4)+3,i//m*(T+4)+3),f"{i+1} {r['band']}{r['z']:.0f} R{r['R']:.0f} q{r['sh']['q']}",fill='yellow')
    im.save('t/isl.png')
