# picture: the sky at one colour after everything known is taken off; the same with a made-up glow put in; and the limits
import os,sys
for v in("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS"): os.environ[v]="1"
import numpy as np; sys.argv=['x','none']; from final import *; import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from matplotlib.colors import LinearSegmentedColormap
plt.rcParams.update({'font.family':'Segoe UI','font.size':13}); BG,FG,GR='#0b0d12','#f2f4f8','#aab2bf'
d=loadf([f.replace('\\','/') for f in sorted(glob.glob('out/s_*.npz'))]); _,_,S,_=run(d,FALSE[:1]); x=XG[np.argmin(abs(XG-1.426))]
def left(g):
    I=d['I'].copy(); f=resp(x); s2=np.full(102,np.inf); s2[OK]=S**2; hal=D(d['l'],d['b'],*TRUE)/D0*tr(d,x)
    if g: I=I+np.outer(hal,f*unit(x)*(g/1e-11)**2)
    T=prep(d); T=np.c_[np.ones(len(I)),(T-T.mean(0))/T.std(0)]; tg=f>.03; u=np.where(tg,f/s2,0); u/=(u*f).sum(); ti=np.nonzero(tg)[0]; n1=np.zeros(102,bool); n1[max(ti.min()-1,0):ti.max()+2]=True; n1|=f>.002
    use=[k for k in OK if not n1[k]]; X=I[:,use]; m=np.median(X,0); X=(X-m)/(1.4826*np.median(abs(X-m),0)); M=np.c_[T,X]; y=I[:,ti]@u[ti]; w=np.ones(len(I)); sc=1.4826*np.median(abs(y-np.median(y))); y=(y-np.median(y))/sc
    for _ in range(5): Mw=M*w[:,None]; c=np.linalg.solve(M.T@Mw+np.eye(M.shape[1])*1e-9*len(I),Mw.T@y); r=y-M@c; sd=1.4826*np.median(abs(r)); a=abs(r)/sd; w=np.where(a<2,1,2/np.maximum(a,1e-9))*(a<7)
    return r*sc,w,hal
l,b=np.radians(d['l']),np.radians(d['b']); V=np.c_[np.cos(b)*np.cos(l),np.cos(b)*np.sin(l),np.sin(b)]
gx,gy=np.meshgrid(np.linspace(-1,1,520),np.linspace(-1,1,260)); ok=gx**2+gy**2<1; th=np.arcsin(np.clip(gy,-1,1)); B=np.arcsin(np.clip((2*th+np.sin(2*th))/np.pi,-1,1)); LO=-np.pi*gx/np.maximum(np.cos(th),1e-6); ok&=abs(LO)<=np.pi
Q=np.stack([np.cos(B)*np.cos(LO),np.cos(B)*np.sin(LO),np.sin(B)],-1)[ok]; out=abs(B[ok])<np.radians(20)
def sky(r,w,fw=9):
    s=np.radians(fw)/2.355; o=np.zeros(len(Q))
    for i in range(0,len(Q),4000): k=np.exp((Q[i:i+4000].astype("f4")@V.T.astype("f4")-1)/np.float32(s**2))*w.astype("f4"); o[i:i+4000]=(k@r)/np.maximum(k.sum(1),1e-9)
    o[out]=np.nan; m=np.full(gx.shape,np.nan); m[ok]=o; return m
G=4.7e-11; r0,w0,_=left(0); r1,w1,h=left(G); m0,m1=sky(r0,w0)*1e3,sky(r1,w1)*1e3; v=np.nanpercentile(abs(m1),99.3); print('x',x,'mass',2.4797/x,'scale',v,'rms real',np.nanstd(m0),'planted',np.nanstd(m1))
cm=LinearSegmentedColormap.from_list('c',['#257de0','#16202e','#f47230']); cm.set_bad('#1a1d24')
F=plt.figure(figsize=(16,12.4),facecolor=BG)
F.text(.05,.955,'Does dark matter glow?  We found no glow.',color=FG,fontsize=27,weight='bold'); F.text(.05,.895,'If dark matter particles fall apart into light, the whole sky must shine a little in one exact color, most toward the middle of the Milky Way.\nWe looked for that pattern in 7,731 star-free pieces of NASA\'s new SPHEREx sky map, at 400 test colors.',color=GR,fontsize=14.5,linespacing=1.45)
for q,(m,t,s) in enumerate(((m0,'The real sky','at 1.43 micrometers, after everything known is taken off'),(m1,'The same sky with a made-up glow added','the strongest dark matter glow that old stars would still allow'))):
    a=F.add_axes([.05+.465*q,.545,.435,.285]); a.imshow(np.ma.masked_invalid(np.where(ok,m,np.nan)),origin='lower',extent=[-2,2,-1,1],cmap=cm,vmin=-v,vmax=v,interpolation='bilinear'); im=a.images[0]; t_=np.linspace(0,2*np.pi,300); a.plot(2*np.cos(t_),np.sin(t_),color='#5b6472',lw=1); im.set_clip_path(matplotlib.patches.Ellipse((0,0),4,2,transform=a.transData)); a.set_xlim(-2.02,2.02); a.set_ylim(-1.02,1.02); a.axis('off'); a.text(0,0,'Milky Way, left out',color=GR,ha='center',va='center',fontsize=12); a.set_title(t,color=FG,fontsize=17,pad=24); a.text(0,1.045,s,color=GR,ha='center',fontsize=12.5)
c=F.add_axes([.39,.523,.22,.012]); cb=F.colorbar(im,cax=c,orientation='horizontal'); cb.outline.set_visible(False); c.tick_params(colors=GR,labelsize=11); F.text(.5,.473,'fainter than expected  –  brighter than expected   (thousandths of a MJy/sr)',color=GR,ha='center',fontsize=12)
z=np.load('limit_all.npz'); a=F.add_axes([.085,.07,.875,.345],facecolor=BG); lam=z['x']; o=np.argsort(lam); mm=2.4797/lam[o]; g=np.where(z['known'][o],np.nan,z['G'][o])
J1=np.loadtxt('lim/JWST_Pinetti.txt'); s=(J1[:,0]>.45)&(J1[:,0]<3.6)&(J1[:,1]<1e-9); a.fill_between(mm,z['G'][o],1e-9,color='#f47230',alpha=.10,lw=0); a.plot(mm,z['G'][o],color='#f47230',lw=1.6,alpha=.45); a.plot(mm,g,color='#f47230',lw=2.4); a.axhline(4.7e-11,color='#8a93a3',lw=1.4,ls=(0,(6,4))); 
if s.sum()>5:
    e=np.geomspace(.46,3.5,60); med=[np.median(J1[s,1][(J1[s,0]>=p)&(J1[s,0]<q_)]) if ((J1[s,0]>=p)&(J1[s,0]<q_)).any() else np.nan for p,q_ in zip(e[:-1],e[1:])]; a.plot(np.sqrt(e[:-1]*e[1:]),med,color='#257de0',lw=2); i=len(med)//2; a.text(1.05,np.nanmedian(med)*2.1,'Webb telescope, small patches of sky (Pinetti 2025): much deeper',color=FG,fontsize=13)
a.text(2.42,5.3e-11,'above this line: old stars would burn out too fast',color=GR,fontsize=12.5); a.text(1.45,1.3e-10,'ruled out by this test',color=FG,fontsize=14); a.text(3.3,8.2e-12,'this test, whole sky (pale: next to known lines of air, gas and dust)',color=FG,fontsize=13,ha='right')
a.set_yscale('log'); a.set_xlim(.49,3.35); a.set_ylim(1e-13,3e-10); a.set_xlabel('mass of the dark matter particle, electronvolts',color=GR); a.set_ylabel('link to light, per GeV',color=GR); a.tick_params(colors=GR); [q.set_color('#3a4250') for q in a.spines.values()]; a.spines[['top','right']].set_visible(False)
F.savefig('dark_glow.jpg',dpi=108,facecolor=BG,pil_kwargs=dict(quality=92))
