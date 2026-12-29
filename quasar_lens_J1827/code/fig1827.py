import numpy as np,json,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from matplotlib.gridspec import GridSpec; from zq import *
plt.rcParams.update({'font.family':'Segoe UI','font.size':12,'text.color':'#e8eaf0','axes.labelcolor':'#c9ced8','xtick.color':'#c9ced8','ytick.color':'#c9ced8'}); BG='#0b0d12'
z=np.load('st/c2768_p714_m.npz'); K={'VIS':10**(-.4*24.5),'J':10**(-.4*30.1),'H':10**(-.4*30.0)}; c=z['VIS_d'].shape[0]//2; h=16; cy,cx=c+0,c+0; q=np.s_[cy-h:cy+h+1,cx-h:cx+h+1]; w=np.array([.55,.75,1.6]); b=('H','J','VIS')
sg=(np.array([np.median(z[x+'_r'][q])*K[x]*1e10 for x in b])*w).mean()
def rgb(f,soft=.10,p=99.8,bg=0):
    A=np.stack([f(x)[q]*K[x]*1e10 for x in b],-1)*w; A=A-bg*np.percentile(A,3,axis=(0,1)); I=A.mean(-1,keepdims=True); ref=np.percentile(I,p); m=np.arcsinh(np.clip(I,0,None)/(soft*ref))/np.arcsinh(1/soft); return np.clip(A/np.clip(I,1e-9,None)*m,0,1)
fig=plt.figure(figsize=(13,11),facecolor=BG); G=GridSpec(2,2,height_ratios=[1.28,1],hspace=.17,wspace=.04,left=.065,right=.985,top=.95,bottom=.095); ex=[-h*.1-.05,h*.1+.05]*2
P={'A':(3.44,3.85),'B':(-2.19,-4.03),'G':(-.18,1.56)}; xy={k:((v[0]-(cx-c))*.1,(v[1]-(cy-c))*.1) for k,v in P.items()}
for i,(f,t) in enumerate(((lambda x:z[x+'_d'],'J1827+7126 as Euclid sees it'),(lambda x:z[x+'_d']-z[x+'_a']-z[x+'_b'],'The two quasar points taken away'))):
    a=fig.add_subplot(G[0,i]); a.imshow(rgb(f,.12 if i==0 else .25,99.9 if i==0 else 98.5),origin='lower',extent=ex,interpolation='bicubic'); a.set_xticks([]); a.set_yticks([]); a.set_title(t,fontsize=15,color='white',pad=9); [s.set_visible(False) for s in a.spines.values()]
    a.plot([.5,1.5],[-1.5,-1.5],color='white',lw=2.5); a.text(1.0,-1.45,'1 arcsecond',ha='center',va='bottom',fontsize=11,color='white')
    if i==0:
        for k,l,o in(('A','quasar, image 1',(.35,.95)),('B','quasar, image 2',(-.45,-1.0))): a.annotate(l,xy=xy[k],xytext=(xy[k][0]+o[0],xy[k][1]+o[1]),color='white',fontsize=12.5,ha='center',arrowprops=dict(arrowstyle='-',color='white',lw=1,shrinkB=9))
    a.annotate('galaxy in front' if i==0 else 'the galaxy in between stays',xy=xy['G'],xytext=(-1.0,1.3) if i==0 else (-.75,1.35),color='#ffd76a',fontsize=12.5,ha='center',arrowprops=dict(arrowstyle='-',color='#ffd76a',lw=1,shrinkB=7))
import two_light as W
a=fig.add_subplot(G[1,:],facecolor=BG); zz=1.357; bst,_=W.run('J1827',zz,ZL=np.arange(.18,.27,.01)); u=min(bst,key=lambda t:t[0]); print('zl',u[1],u[2],u[0]); x,f,e,r=_[:4]; cc=u[3]
g=np.exp(np.linspace(np.log(.75),np.log(5),1500)); rg=np.select([g<2.42,g<3.82,g<4.42],[41,35,112],128); QG=[W.obs(W.red(q_,E),g,rg,zz) for q_ in W.Q for E in(0,.05,.1,.2,.35)]; Tg,ng=lines(g,rg,zz); _,nm=lines(x,r,zz)
yg=W.obs(W.G[u[2]],g,rg,u[1])*cc[0]; yq=sum(v*t for v,t in zip(cc[1:11],QG))
for v,n in zip(cc[11:],nm): yq=yq+(v*Tg[:,ng.index(n)] if n in ng else 0)
y=yg+yq; a.plot(g,yg,color='#ffd76a',lw=1.8,zorder=2); a.plot(g,yq,color='#00b894',lw=1.8,zorder=2); a.plot(g,y,color='#f47230',lw=2.2,zorder=2)
E_=np.exp(np.arange(np.log(.75),np.log(5.02),.0165)); D=[]
for lo,hi in zip(E_,E_[1:]):
    i=(x>=lo)&(x<hi)
    if i.sum(): v=1/e[i]**2; D.append(((x[i]*v).sum()/v.sum(),(f[i]*v).sum()/v.sum(),v.sum()**-.5))
D=np.array(D); a.plot(g,y,color='#f47230',lw=2,zorder=2); a.errorbar(D[:,0],D[:,1],D[:,2],fmt='o',ms=4.5,color='#6db3ff',lw=1,zorder=3)
for l0,n in((.4980,'hydrogen + oxygen'),(.6565,'hydrogen (H-alpha)'),(1.086,'helium'),(1.8756,'hydrogen')): X=l0*(1+zz); Y=np.interp(X,g,y); a.text(X,max(Y,D[abs(D[:,0]/X-1)<.03,1].max())+45,n,ha='center',fontsize=11.5,color='white')
a.set_xscale('log'); a.set_xlim(.75,5); a.set_ylim(0,900); a.text(1.02,120,'the galaxy in front',color='#ffd76a',fontsize=12); a.text(.79,6,'the quasar behind it',color='#00b894',fontsize=12); a.text(2.02,478,'both together',color='#f47230',fontsize=12); a.set_xticks([.8,1,1.5,2,3,4,5]); a.get_xaxis().set_major_formatter(matplotlib.ticker.FormatStrFormatter('%g')); a.minorticks_off(); a.grid(axis='y',color='#222733'); a.set_axisbelow(True); [a.spines[s].set_visible(False) for s in('top','right','left')]; a.spines['bottom'].set_color('#444b5a'); a.tick_params(length=0)
a.set_xlabel('Colour of the light, micrometres (all invisible to the eye)'); a.set_ylabel('Brightness, microjansky'); a.set_title('Two lights in one spectrum (SPHEREx): a galaxy at redshift 0.22 and a quasar at redshift 1.357',loc='left',fontsize=14,color='white',pad=9)
fig.text(.985,.012,'Pictures: ESA Euclid DR1. Spectrum: NASA SPHEREx DR1.',ha='right',fontsize=10.5,color='#9aa1b0'); fig.savefig('spx/J1827_fig.jpg',dpi=130,facecolor=BG,pil_kwargs=dict(quality=91))
