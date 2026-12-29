import json,numpy as np; import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import Wedge,Polygon
plt.rcParams['font.family']='Segoe UI'; BG='#0b0d12'; T=[o for o in json.load(open('twl.json')) if o['cont']<40]; O=json.load(open('prof.json')); RAY=.1489
fig=plt.figure(figsize=(16,9.6),facecolor=BG)
fig.text(.04,.93,'Sunlight sweeps through a cloud of floating nitrogen',color='white',fontsize=26,weight='bold')
fig.text(.04,.888,'Before dawn the ground is dark, but far above it the Sun already shines. As the edge of the sunlight sinks, more and more of the storm\'s nitrogen lights up in violet.',color='#c9d1dc',fontsize=13.2)
# left: the geometry, to scale
ax=fig.add_axes([.03,.12,.44,.73]); ax.set_facecolor(BG); ax.set_aspect('equal'); ax.axis('off'); R=6371
hs=[760,610,440,320]; net=[o['vertical_net'] for o in O if o['plate']==362]; tm=['3:33 AM','3:51 AM','4:12 AM','4:30 AM']
th=np.linspace(-.5,.5,400); ax.fill(np.r_[R*np.sin(th),0],np.r_[R*np.cos(th),R-900],color='#1b2230'); ax.plot(R*np.sin(th),R*np.cos(th),color='#4c5a73',lw=1.5); ax.fill_between(R*np.sin(th),R*np.cos(th),(R+90)*np.cos(th*1.0),color='#2b3f63',alpha=.55,lw=0)
# sun rays from the right, tangent to the Earth, crossing x=0 at height h: angle a with cos a=R/(R+h)
for h,n,t in zip(hs,net,tm):
    a=np.arccos((R+20)/(R+h)); x=np.array([1010,-240]); y=(R+h)-x*np.tan(a); ax.plot(x,y,color='#ffd98a',lw=1.6,alpha=.9); ax.text(-255,y[1],t,color='#ffd98a',ha='right',va='center',fontsize=12.5)
nn=np.linspace(R+100,R+1050,300); d=np.exp(-(nn-R-300)/264); d[nn<R+300]=1
for y0,y1,v in zip(nn[:-1],nn[1:],d): ax.fill_between([-55,55],y0,y1,color='#9a86ff',alpha=float(np.clip(v,0,1)**.7)*.9,lw=0)
ax.text(75,R+965,'nitrogen ions above\nthe telescope',color='#b7a6ff',fontsize=12.5,va='center')
ax.plot([0],[R+8],marker='^',ms=11,color='white'); ax.text(0,R-50,'telescope,\nstill in the dark',color='white',ha='center',va='top',fontsize=12.5); ax.text(990,R+560,'sunlight',color='#ffd98a',fontsize=13,ha='right')
ax.set_xlim(-560,1010); ax.set_ylim(R-330,R+1130)
for h in (200,400,600,800,1000): ax.plot([-60,-75],[R+h]*2,color='#8a94a3',lw=1)
ax.text(-540,R-300,'31 March 2001, local time. Heights are to scale.',color='#8a94a3',fontsize=11.5)
# right: light against height
b=fig.add_axes([.55,.135,.42,.70]); b.set_facecolor(BG); q=[o for o in T if o['dst']>-30 and o['h']<1300]; b.scatter([max(o['n391'],8)*RAY for o in q],[o['h'] for o in q],s=16,color='#5c6675',alpha=.75,lw=0,zorder=2)
for p,c,l,dx,dy,i in ((362,'#8f7bf0','31 March 2001, dawn',1.09,18,1),(1923,'#d9631f','10 November 2004, dawn',1.1,25,1),(554,'#0a9c7d','1 April 2001, dusk',1.12,-32,0),(1868,'#c08a12','9 November 2004, dawn',1.15,-10,-1)):
    z=sorted([o for o in O if o['plate']==p],key=lambda o:o['h']); X=[o['rayleigh'] for o in z]; Y=[o['h'] for o in z]; b.plot(X,Y,color=c,lw=2.2,marker='o',ms=9,mec=BG,mew=1.5,zorder=4)
b.set_xscale('log'); b.set_xlim(1.2,900); b.set_ylim(240,1200); b.set_xticks([2,5,10,20,50,100,200,500]); b.set_xticklabels(['2','5','10','20','50','100','200','500'])
for x,y,l,c,ha in ((190,470,'31 March 2001, dawn','#b7a6ff','left'),(38,830,'10 November 2004, dawn','#ff9a5c','left'),(3.0,1165,'quiet nights','#aab4c2','left'),(500,272,'9 November 2004, dawn','#e3b64a','right'),(500,250,'','#fff','left')): b.text(x,y,l,color=c,fontsize=12.5,ha=ha,va='center')
b.annotate('1 April 2001, dusk',(48,480),(150,585),color='#39c9a8',fontsize=12.5,arrowprops=dict(arrowstyle='-',color='#39c9a8',lw=1)); 
b.set_xlabel('violet light at 391 nm (Rayleigh)',color='#c9d1dc',fontsize=12.5); b.set_ylabel('sunlight reaches down to this height (km)',color='#c9d1dc',fontsize=12.5); b.tick_params(colors='#8a94a3',labelsize=11.5,length=0); b.grid(color='#1d2430',lw=.8); b.set_axisbelow(True); [s.set_visible(False) for s in b.spines.values()]
fig.text(.04,.03,'Data: Sloan Digital Sky Survey, sky column of single exposures of about 15 minutes. Grey: %d exposures at dusk and dawn from quiet nights. One Rayleigh is a standard unit for faint sky glow.\nBrandon Lang with Claude, an AI by Anthropic, 29 December 2026. Not peer reviewed.'%len(q),color='#8a94a3',fontsize=10.5)
fig.savefig('blue_2001.png',dpi=105,facecolor=BG)
