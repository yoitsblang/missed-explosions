import json,math,numpy as np,random; import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from load import *; from astropy.cosmology import FlatLambdaCDM; from collections import Counter
from astropy.coordinates import SkyCoord
C=json.load(open('count.json')); I=json.load(open('ir.json')); co=FlatLambdaCDM(71,.27); DM=lambda z:co.comoving_distance(z).value
FIX={'2121+053':(.5891,'wrong'),'1716+686':(.3357,'wrong'),'1920-211':(.874,'wrong'),'1717+178':(.6645,'prob')}
R=[]
for t in T:
    b=fl(t['beta-max']); z=fl(t['z'])
    if not b: continue
    i=t['ID']; s=C[i]; r=I.get(i); r=r[0] if r else None
    if s not in('spec','eye') and r and (r.get('sig') or 0)>=5: s='ir'
    n=b
    if i in FIX: s=FIX[i][1]; n=b*DM(FIX[i][0])/DM(z); print(i,t['OName'],b,z,'->',round(n,1),FIX[i][0],'Mpc',round(DM(z)),round(DM(FIX[i][0])),'power',round((DM(FIX[i][0])*(1+FIX[i][0])/DM(z)/(1+z))**2,1))
    R.append((SkyCoord(float(t['_RA']),float(t['_DE']),unit='deg').galactic.l.deg,b,n,s,t['OName'],i))
R.sort(); N=len(R); print(N,Counter(r[3] for r in R)); r1=sorted((r[1] for r in R),reverse=True); r2=sorted((r[2] for r in R),reverse=True)
for r in R:
    if r[5] in FIX: print(r[4],'rank',r1.index(r[1])+1,'->',r2.index(r[2])+1)
top=[r for r in R if r[1]>=15]; print(len(top),Counter(r[3] for r in top)); json.dump(R,open('final.json','w'))
BG='#0b0d12'; COL={'spec':'#257de0','eye':'#257de0','ir':'#257de0','?':'#69728a','no z':'#69728a','wrong':'#f47230','prob':'#00b894'}
fig=plt.figure(figsize=(14,14),facecolor=BG); ax=fig.add_axes([.02,.02,.96,.96]); ax.set_facecolor(BG); ax.set_xlim(-46,46); ax.set_ylim(-47,46); ax.axis('off'); rng=np.random.default_rng(3)
for q in(10,20,30,40):
    ax.add_patch(plt.Circle((0,0),q,fill=False,ec='#2b3140',lw=1,zorder=0)); ax.text(0,-q-.1,f'{q} times light',color='#aab2c4',fontsize=13,ha='center',va='center',zorder=13,bbox=dict(fc=BG,ec='none',pad=1.2))
def ray(a,r0,r1_,c,w,al,z=2):
    k=60; r=np.linspace(r0,r1_,k)
    for j in range(k-1): ax.plot([r[j]*math.cos(a),r[j+1]*math.cos(a)],[r[j]*math.sin(a),r[j+1]*math.sin(a)],c=c,lw=w,alpha=al*(.18+.82*(j/k)**1.3),solid_capstyle='butt',zorder=z)
    ax.scatter([r1_*math.cos(a)],[r1_*math.sin(a)],s=w*14,c=c,alpha=min(1,al+.1),lw=0,zorder=z+1); ax.scatter([r1_*math.cos(a)],[r1_*math.sin(a)],s=w*70,c=c,alpha=.13*al,lw=0,zorder=z)
for k,(ra,b,n,s,nm,i) in enumerate(R):
    a=math.pi/2-2*math.pi*k/N
    if i in FIX:
        g=max(b,n); c=COL[s]
        if b>n: ax.plot([n*math.cos(a),b*math.cos(a)],[n*math.sin(a),b*math.sin(a)],c='#ffffff',lw=1.6,ls=(0,(2,3)),alpha=.75,zorder=5); ax.scatter([b*math.cos(a)],[b*math.sin(a)],s=95,fc=BG,ec='#ffffff',lw=1.6,zorder=6)
        ray(a,.6,n,c,4.2,1,7); print(nm,'angle',round(math.degrees(a)))
        if n>b: ax.scatter([b*math.cos(a)],[b*math.sin(a)],s=95,fc=BG,ec='#ffffff',lw=1.6,zorder=9)
    else: ray(a,.6,b,COL[s],1.7,.95 if s in('spec','ir','eye') else .8)
ax.scatter([0],[0],s=500,c='#fff',alpha=.12,lw=0,zorder=10); ax.scatter([0],[0],s=90,c='#fff',lw=0,zorder=11)
json.dump({r[5]:(math.pi/2-2*math.pi*k/N,r[1],r[2]) for k,r in enumerate(R) if r[5] in FIX},open('ang.json','w'))
A=json.load(open('ang.json'))
def lab(i,rr,txt,ha,dx=0,dy=0):
    a,b,n=A[i]; ax.annotate(txt,(rr*math.cos(a),rr*math.sin(a)),(rr*math.cos(a)+dx,rr*math.sin(a)+dy),color='#fff',fontsize=15,ha=ha,va='center',zorder=12,bbox=dict(fc=BG,ec='#59627a',pad=5,lw=.8),arrowprops=dict(arrowstyle='-',color='#8a93a6',lw=.9))
exec(open('labels.py').read())
fig.savefig('fastest.png',dpi=100,facecolor=BG)
