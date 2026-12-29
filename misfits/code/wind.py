import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import json,sys,numpy as np; M='DATA/misfit/'; sys.path.insert(0,M); os.chdir(M); import fit; sys.path.insert(0,'DATA/lens'); os.chdir('DATA/lens'); import zq; os.chdir(M)
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from scipy.ndimage import gaussian_filter1d as gf
t='39627944515079750'; Z=2.387; X=10**fit.G; f,w=fit.spec(t); m=w>0; g=np.interp(X,X[m],f[m])
BG='#0b0d12'; plt.rcParams.update({'font.family':'Segoe UI','text.color':'#e8ebf2','axes.labelcolor':'#aab2c3','xtick.color':'#aab2c3','ytick.color':'#aab2c3','axes.edgecolor':'#333a48','axes.facecolor':BG,'figure.facecolor':BG,'font.size':15})
fig=plt.figure(figsize=(14,12.4)); a=fig.add_axes([.07,.455,.89,.36]); b=fig.add_axes([.07,.09,.89,.25])
def vel(l): r=(X/(l*(1+Z)))**2; return (r-1)/(r+1)*299.792
for l,c,nm,off in((1549.06,'#f47230','carbon (C IV)',1.0),(1240.1,'#4d8dff','nitrogen (N V)',0.0)):
    v=vel(l); i=(v>-47.5)&(v<-20); y=gf(g,1.2); n=np.median(y[(v>-30)&(v<-20)]); a.plot(v[i],y[i]/n+off,c=c,lw=2); a.text(-20.3,off+1.17,nm,color=c,ha='right',fontsize=18,weight='bold')
a.axvspan(-44.3,-36.3,color='#ffffff',alpha=.07,lw=0); a.set_xlim(-47.5,-20); a.set_ylim(0,2.55); a.set_yticks([]); a.set_xlabel('speed of the gas toward us, in thousand km per second'); a.set_xticks([-45,-40,-35,-30,-25,-20]); a.set_xticklabels(['45','40','35','30','25','20'])
a.text(-40.3,2.36,'the wind: about 41,000 km per second',ha='center',fontsize=17,color='#ffffff')
a.annotate('a quiet cloud\non the way',(-30.6,1.55),(-28.2,1.36),fontsize=14,color='#aab2c3',arrowprops=dict(arrowstyle='-',color='#5c6577'),va='center')
os.chdir('DATA/lens'); x,F,e,r,_=zq.load('mf_'+t); os.chdir(M); k,s=zq.clean(x,F,e,r); x,F,e=x[k],F[k],e[k]*s; B=np.exp(np.linspace(np.log(1.05),np.log(3.6),46)); q=np.digitize(x,B); P=[((x[q==j]/e[q==j]**2).sum()/(1/e[q==j]**2).sum(),(F[q==j]/e[q==j]**2).sum()/(1/e[q==j]**2).sum(),(1/e[q==j]**2).sum()**-.5) for j in range(1,46) if (q==j).any()]; P=np.array(P).T
b.errorbar(P[0],P[1],P[2],fmt='o',c='#00b894',ecolor='#0c6b58',ms=7,lw=1.6); b.plot(P[0],P[1],c='#00b894',lw=.9,alpha=.6); b.set_yticks([]); b.set_xlim(1.05,3.6); b.set_ylim(300,860); b.set_xlabel('color in the infrared, in micrometres'); h=.6565*(1+Z); b.axvline(h,color='#ffffff',lw=1,ls=(0,(4,4)),alpha=.7); b.text(h+.03,800,'glowing hydrogen: this fixes the distance',fontsize=16)
fig.text(.07,.955,'Filed as a star. Really a black hole with a furious wind.',fontsize=29,weight='bold',color='#ffffff')
fig.text(.07,.862,'J115246.46+063649.4 in Virgo: its light traveled 10.8 billion years. Gas in front of it swallows two colors, one of carbon and\none of nitrogen. Both gaps stand at the same speed: the gas flies toward us at 14 percent of the speed of light.',fontsize=16.5,color='#c4cad8',linespacing=1.5)
fig.text(.07,.36,'A second telescope, NASA\'s SPHEREx',fontsize=17,weight='bold',color='#ffffff')
fig.text(.07,.018,'Light: DESI Data Release 1 (CC BY 4.0), SPHEREx (NASA/JPL-Caltech). Work: Brandon Lang with Claude, an AI by Anthropic, 29 December 2026. Not peer reviewed.',fontsize=12,color='#7f8799')
plt.savefig('sh/wind.png',dpi=110)
from scipy.integrate import quad; print(977.8/70*quad(lambda u:1/((1+u)*(.3*(1+u)**3+.7)**.5),0,Z)[0])
for l0 in(4520,4575,4645): zz=l0/1549.06-1; R=((1+Z)/(1+zz))**2; print(l0,round((R-1)/(R+1),4),round((R-1)/(R+1)*299792))
