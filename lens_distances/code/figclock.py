import numpy as np,json,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from matplotlib.gridspec import GridSpec; from zq import *; import two_light as W
plt.rcParams.update({'font.family':'Segoe UI','font.size':12,'text.color':'#e8eaf0','axes.labelcolor':'#c9ced8','xtick.color':'#c9ced8','ytick.color':'#c9ced8'}); BG='#0b0d12'
z=np.load('st/c0906_m436.npz'); C0=80; K={'VIS':10**(-.4*24.5),'J':10**(-.4*30.1),'H':10**(-.4*30.0)}
def ch(x,h): d=z[x][C0-h:C0+h+1,C0-h:C0+h+1].astype(float); o=np.concatenate([z[x][:12].ravel(),z[x][-12:].ravel()]); return (d-np.median(o[o!=0]))*K[x]*1e10*(d!=0)
def rgb(h,soft,p):
    A=np.stack([ch(x,h) for x in ('H','J','VIS')],-1)*np.array([.55,.75,2.4]); B0=np.stack([z[x][C0-h:C0+h+1,C0-h:C0+h+1]==0 for x in ('H','J','VIS')],-1); print('masked',B0.sum((0,1)))
    from scipy.ndimage import binary_dilation
    for j in range(3):
        b=binary_dilation(B0[...,j],iterations=2)
        if B0[...,j].sum()>3:
            o=[t for t in (1,0,2) if t!=j and B0[...,t].sum()<=3]; ring=binary_dilation(b,iterations=5)&~b
            if o: A[...,j]=np.where(b,A[...,o[0]]*np.median(A[...,j][ring])/np.median(A[...,o[0]][ring]),A[...,j])
    I=A.mean(-1,keepdims=True); I=np.maximum(I,1e-9); ref=np.percentile(I,p); m=np.arcsinh(np.clip(I,0,None)/(soft*ref))/np.arcsinh(1/soft); o=A/I*m; mx=o.max(-1,keepdims=True); return np.clip(np.where(mx>1,o/mx,o),0,1)
fig=plt.figure(figsize=(13,11),facecolor=BG); G=GridSpec(2,2,height_ratios=[1.28,1],hspace=.17,wspace=.04,left=.065,right=.985,top=.95,bottom=.095)
xy={'A':(.65,.6),'B':(-.5,-.85)}
for i,(h,t) in enumerate(((55,'J0602-4335 as Euclid sees it'),(22,'The middle, enlarged (visible light only)'))):
    ex=[-h*.1-.05,h*.1+.05]*2; a=fig.add_subplot(G[0,i])
    if i==0: a.imshow(rgb(h,.02,99.95),origin='lower',extent=ex,interpolation='bicubic')
    else: v=ch('VIS',h); r=np.percentile(v,99.7); a.imshow(np.arcsinh(np.clip(v,0,None)/(.05*r)),origin='lower',extent=ex,interpolation='bicubic',cmap='bone',vmax=np.arcsinh(1/.05))
    a.set_xticks([]); a.set_yticks([]); a.set_title(t,fontsize=15,color='white',pad=9); [q.set_visible(False) for q in a.spines.values()]
    u=1 if i else 2; X=h*.1*.9; a.plot([X-u,X],[-X,-X],color='white',lw=2.5); a.text(X-u/2,-X*.97,'%d arcsecond%s'%(u,'s' if u>1 else ''),ha='center',va='bottom',fontsize=11,color='white')
    if i:
        for k,l,o in(('A','quasar, image 1',(.55,.8)),('B','quasar, image 2',(-.5,-.75))): a.annotate(l,xy=xy[k],xytext=(xy[k][0]+o[0],xy[k][1]+o[1]),color='white',fontsize=12.5,ha='center',arrowprops=dict(arrowstyle='-',color='white',lw=1,shrinkB=9))
        a.annotate('galaxy in front, a disk\nseen from the side',xy=(-.75,.85),xytext=(-1.25,1.55),color='#ffd76a',fontsize=12.5,ha='center',arrowprops=dict(arrowstyle='-',color='#ffd76a',lw=1,shrinkB=3))
a=fig.add_subplot(G[1,:],facecolor=BG); zz=2.915; bst,_=W.run('o_c0906_m436',zz,ZL=np.arange(.18,.30,.01)); u=min(bst,key=lambda t:t[0]); print('zl',u[1],u[2],u[0]); x,f,e,r=_[:4]; cc=u[3]
g=np.exp(np.linspace(np.log(.75),np.log(5),1500)); rg=np.select([g<2.42,g<3.82,g<4.42],[41,35,112],128); QG=[W.obs(W.red(q_,E),g,rg,zz) for q_ in W.Q for E in(0,.05,.1,.2,.35)]; Tg,ng=lines(g,rg,zz); _n,nm=lines(x,r,zz)
yg=W.obs(W.G[u[2]],g,rg,u[1])*cc[0]; yq=sum(v*t for v,t in zip(cc[1:11],QG))
for v,n in zip(cc[11:],nm): yq=yq+(v*Tg[:,ng.index(n)] if n in ng else 0)
y=yg+yq; a.plot(g,yg,color='#ffd76a',lw=1.8,zorder=2); a.plot(g,yq,color='#00b894',lw=1.8,zorder=2); a.plot(g,y,color='#f47230',lw=2.2,zorder=2)
E_=np.exp(np.arange(np.log(.75),np.log(5.02),.0165)); D=[]
for lo,hi in zip(E_,E_[1:]):
    i=(x>=lo)&(x<hi)
    if i.sum(): v=1/e[i]**2; D.append(((x[i]*v).sum()/v.sum(),(f[i]*v).sum()/v.sum(),v.sum()**-.5))
D=np.array(D); a.errorbar(D[:,0],D[:,1],D[:,2],fmt='o',ms=4.5,color='#6db3ff',lw=1,zorder=3); top=1000
for l0,n in((.2799,'magnesium'),(.4980,'hydrogen + oxygen'),(.6565,'hydrogen (H-alpha)'),(1.086,'helium')):
    X=l0*(1+zz)
    if .78<X<4.9: Y=np.interp(X,g,y); s=abs(D[:,0]/X-1)<.03; a.text(X,max(Y,D[s,1].max() if s.any() else 0)+top*.045,n,ha='center',fontsize=11.5,color='white')
for X,t_,cl in ((1.05,'the galaxy in front','#ffd76a'),(1.05,'the quasar behind it','#00b894')): Y=np.interp(X,g,yg if 'front' in t_ else yq); a.text(X,Y+top*(-.06 if 'behind' in t_ else -.06),t_,color=cl,fontsize=12)
a.text(1.36,610,'both together',color='#f47230',fontsize=12)
a.set_xscale('log'); a.set_xlim(.75,5); a.set_ylim(0,960); a.set_xticks([.8,1,1.5,2,3,4,5]); a.get_xaxis().set_major_formatter(matplotlib.ticker.FormatStrFormatter('%g')); a.minorticks_off(); a.grid(axis='y',color='#222733'); a.set_axisbelow(True); [a.spines[s].set_visible(False) for s in('top','right','left')]; a.spines['bottom'].set_color('#444b5a'); a.tick_params(length=0)
a.set_xlabel('Colour of the light, micrometres (all invisible to the eye)'); a.set_ylabel('Brightness, microjansky'); a.set_title('Two lights in one spectrum (SPHEREx): a galaxy at redshift 0.24 and a quasar at redshift 2.92',loc='left',fontsize=14,color='white',pad=9)
fig.text(.985,.012,'Pictures: ESA Euclid DR1. Spectrum: NASA SPHEREx DR1.',ha='right',fontsize=10.5,color='#9aa1b0'); fig.savefig('spx/J0602_fig.jpg',dpi=110,facecolor=BG,pil_kwargs=dict(quality=91))
